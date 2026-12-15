import re
from collections import defaultdict
from datetime import datetime

import scrapy
from city_scrapers_core.items import Meeting
from city_scrapers_core.spiders import LegistarSpider
from scrapy import signals
from twisted.python.failure import Failure

CITY_HALL_ADDRESS = "414 E 12th St, Kansas City, MO 64106"
TBD_LOCATION = {"name": "TBD", "address": ""}
VIRTUAL_LOCATION = {"name": "Virtual", "address": ""}

_STREET_SUFFIX = (
    r"Street|St|Avenue|Ave|Boulevard|Blvd|Parkway|Pkwy|Trafficway|Trfy|Tfwy|"
    r"Drive|Dr|Road|Rd|Lane|Ln|Place|Pl|Court|Ct|Terrace|Ter|Way|Plaza|Highway|Hwy"
)
# Downtown KC streets that are frequently written without a suffix
# (e.g. "1125 Locust", "300 Wyandotte Suite 400")
_BARE_STREETS = (
    r"Locust|Walnut|Main|Grand|Wyandotte|Woodland|Oak|Broadway|Baltimore|McGee|"
    r"Holmes|Cherry|Charlotte|Paseo|Prospect|Troost|Vine|Delaware|Central"
)
_DIRECTION = r"(?i:N|S|E|W|NE|NW|SE|SW|North|South|East|West)\.?"
# Street name words must start with a capital letter or digit so that text like
# "Room 2 at the Plaza" is not read as an address
_WORD = r"(?:[A-Z][A-Za-z0-9.'’-]*|\d+(?i:st|nd|rd|th))"
ADDRESS_RE = re.compile(
    r"(?<![\d.+-])\b\d{1,5}\s+"
    rf"(?:{_DIRECTION}\s+)?"
    # At least one word before the suffix, so "4407 Dr. Martin Luther King Jr.
    # Blvd" isn't cut to "4407 Dr"; up to five words, optionally comma-separated
    rf"(?:(?:{_WORD},?\s+){{1,5}}?(?i:{_STREET_SUFFIX})\b\.?|(?i:{_BARE_STREETS})\b)"
    # optional suite / unit
    r"(?:[,;]?\s*(?i:Suite|Ste\.?|#)\s*[A-Za-z0-9-]+(?:\s+St\b)?)?"
    # optional city / state / zip
    r"(?:[,\s]+(?i:Kansas City|KCMO|K\.C\.)(?:[,\s]+(?i:Missouri|MO)\b\.?)?"
    r"(?:[,\s]+\d{5})?)?"
)
URL_RE = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)
CITY_HALL_RE = re.compile(
    r"City\s+Hall|Council Chambers?|Council Committee|Committee (?:Meeting )?Room",
    re.IGNORECASE,
)
VENUE_RE = re.compile(
    r"\b(?:Room|Floor|Hall|Cent(?:er|re)|Building|Suite|Ste|Headquarters|Towers?|"
    r"Offices?|Department|Library|Church|School|Airport|Chambers?|Auditorium|Lobby|"
    r"Museum|Station|Clinic|Hospital|Theat(?:er|re))\b",
    re.IGNORECASE,
)
# "Closed Meeting", "CLOSED SESSION", "having duly voted to close its meeting". Not
# "Any closed session may be held via..." or "Virtual Location for Closed Session",
# which are notes on an open meeting.
CLOSED_RE = re.compile(
    r"(?<!\bany )(?<!\bfor )\bclosed\s+(?:session|meeting)\b|\bvoted\s+to\s+close\b",
    re.IGNORECASE,
)
# "Rescheduled" describing the event itself ("Announces Rescheduled Christmas
# Luncheon"), not a notice that this meeting moved ("rescheduled to 2/1", "has been
# rescheduled", "Meeting Rescheduled due to weather"). "Rescheduled from" is left to
# the core, which treats it as the new meeting unless it reads "from X to Y".
_MONTHS_DAYS = (
    r"jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec|january|february|march|"
    r"april|june|july|august|september|october|november|december|monday|tuesday|"
    r"wednesday|thursday|friday|saturday|sunday"
)
RESCHEDULED_EVENT_RE = re.compile(
    r"(?<!been )(?<!was )(?<!is )(?<!are )(?<!were )\brescheduled\b"
    r"(?=\s+(?!(?:to|for|from|until|till|on|at|due|by|and|or|"
    rf"{_MONTHS_DAYS})\b)[a-z])",
    re.IGNORECASE,
)
VIRTUAL_RE = re.compile(
    r"virtual|zoom|teams|web\s?ex|webinar|web conference|video\s?conference|"
    r"teleconference|conference call|facebook|call[- ]in|dial[- ]in",
    re.IGNORECASE,
)
# Phrases that introduce a venue, e.g. "Parks Building, located at 4600 E 63rd"
# or "The hearing will be hybrid, both in-person at City Hall"
SEGMENT_SPLIT_RE = re.compile(
    r"\n|;|\||,|\s+\b(?:located (?:at|on)|in[- ]person at|held (?:at|on|in)|"
    r"takes place at|will be held)\b\s*",
    re.IGNORECASE,
)
# Phrases that only appear in joining instructions, never in a venue name
STRONG_NOISE_RE = re.compile(
    r"join|click|passcode|password|device|mobile|\bcall\b|link|participate|"
    r"webinar|zoom|teams|cancel|conference id|meeting id|telephone|phone|email|"
    r"contact|\bTTY\b|agenda|notice|scheduled|\d{1,2}:\d{2}|\b[ap]\.m\b|"
    r"\d{3}-\d{4}|\b(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day\b|"
    r"\b(?:January|February|March|April|May|June|July|August|September|October|"
    r"November|December)\s+\d|United States|\d#|local number|\bChicago\b",
    re.IGNORECASE,
)
# Phrases that are noise unless the segment also names a venue
WEAK_NOISE_RE = re.compile(
    r"hearing|will be|\bmeeting\b|hybrid|virtual|session|in[- ]person",
    re.IGNORECASE,
)
SEGMENT_PREFIX_RE = re.compile(
    r"^(?:in[- ]person\b\s*:?|location\s*:|hyb[ri]+d\b\s*-?|"
    r"(?:in|on|at)\b(?:\s+the\b)?)\s*",
    re.IGNORECASE,
)
LOWERCASE_THE_RE = re.compile(r"^the\s+")
# Lines broken in the middle of a venue name, e.g. "10th floor Council\nCommittee"
BROKEN_LINE_RE = re.compile(r"\b(Council|Committee|of|the|and|at)[ \t]*\n\s*")
CITY_STATE_RE = re.compile(
    r"^(?:Kansas City|KCMO|K\.C\.|Missouri|MO)(?:[,\s]+(?:Missouri|MO))?"
    r"(?:[,\s]+\d{5})?\.?$",
    re.IGNORECASE,
)
HAS_CITY_RE = re.compile(r"Kansas City|KCMO|K\.C\.|\b(?:MO|Missouri)\b", re.I)

CITY_LINE_RE = re.compile(
    r"\b(?:Kansas City|KCMO)[,\s]+(?:Missouri|MO)\b\.?(?:[,\s]+\d{5})?", re.IGNORECASE
)


class KancitMissouricitySourceError(Exception):
    """Raised at close when Legistar requests failed or the calendar was empty."""


class KancitMissouricityMixinMeta(type):
    """
    Metaclass that enforces the implementation of required static
    variables in child classes that inherit from KancitMissouricityMixin.
    """

    def __init__(cls, name, bases, dct):
        required_static_vars = ["agency", "name", "bodies"]
        missing_vars = [var for var in required_static_vars if var not in dct]

        if missing_vars:
            missing_vars_str = ", ".join(missing_vars)
            raise NotImplementedError(
                f"{name} must define the following static variable(s): "
                f"{missing_vars_str}."
            )

        super().__init__(name, bases, dct)


class KancitMissouricityMixin(LegistarSpider, metaclass=KancitMissouricityMixinMeta):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.since_year = 2020
        self._scraped_urls = set()
        self._scraped_starts = set()
        self._failed_requests = 0
        # Calendar rows seen for any body. Zero means the calendar is broken,
        # while zero meetings for one agency can be normal.
        self._rows_parsed = 0
        self._meetings_parsed = 0

    timezone = "America/Chicago"
    start_urls = ["https://kansascity.legistar.com/Calendar.aspx"]

    # Legistar calendar requires bypassing robots.txt
    custom_settings = {
        "ROBOTSTXT_OBEY": False,
    }

    # Required attributes to be set by child classes
    name = None
    agency = None
    # Legistar body names whose meetings belong to this agency. Bodies are
    # sometimes renamed or relabeled "(inactive)" while still receiving meetings.
    bodies = []
    classification = None
    time_notes = "Please check the meeting attachment for meeting location details."

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        spider = super().from_crawler(crawler, *args, **kwargs)
        crawler.signals.connect(spider._on_spider_closed, signal=signals.spider_closed)
        return spider

    def start_requests(self):
        for url in self.start_urls:
            yield scrapy.Request(
                url, callback=self.parse, errback=self._handle_error, dont_filter=True
            )

    def parse(self, response):
        """Add the errback to the core Legistar per-year requests."""
        for request in super().parse(response):
            yield request.replace(errback=self._handle_error)

    def _parse_legistar_events_page(self, response):
        """The core yields meetings and next-page requests here. Add the errback
        to the requests."""
        for item in super()._parse_legistar_events_page(response):
            if isinstance(item, scrapy.Request):
                yield item.replace(errback=self._handle_error)
            else:
                yield item

    def _handle_error(self, failure):
        """A failed Legistar request means missing meetings. It is counted and
        reported once when the spider closes."""
        self._failed_requests += 1
        self.logger.warning("Legistar request failed: %r", failure.value)

    def _on_spider_closed(self, spider, reason):
        """Report one error per run if requests failed or the calendar returned
        no rows, so a blocked run doesn't finish as a quiet success."""
        problems = []
        if self._failed_requests:
            problems.append(f"{self._failed_requests} failed request(s)")
        if reason == "finished" and self._rows_parsed == 0:
            problems.append("0 calendar rows parsed")
        if not problems:
            return
        self._report_error(
            KancitMissouricitySourceError(
                f"{self.name} ({self.agency}): {'; '.join(problems)} "
                f"(finish_reason={reason}, meetings={self._meetings_parsed})"
            )
        )

    def _report_error(self, exc):
        """Report an error outside a callback the way Scrapy reports callback
        errors: ERROR log, spider_exceptions stat, and the spider_error signal
        that scrapy_sentry_errors forwards to Sentry."""
        self.logger.error(str(exc))
        self.crawler.stats.inc_value(
            f"spider_exceptions/{exc.__class__.__name__}", spider=self
        )
        self.crawler.signals.send_catch_log(
            signal=signals.spider_error,
            failure=Failure(exc),
            response=None,
            spider=self,
        )

    def _parse_legistar_events(self, response):
        """
        Override parent to parse events only from the calendar table.
        Skip gridUpcomingMeetings to avoid duplicates.
        Uses the iCalendar URL for deduplication.
        """
        events = []

        # Only process the calendar table, skip upcoming meetings table
        events_table = response.css("table.rgMasterTable[id*='gridCalendar']")
        if not events_table:
            return events
        events_table = events_table[0]

        headers = []
        for header in events_table.css("th[class^='rgHeader']"):
            header_text = (
                " ".join(header.css("*::text").extract()).replace("&nbsp;", " ").strip()
            )
            header_inputs = header.css("input")
            if header_text:
                headers.append(header_text)
            elif len(header_inputs) > 0:
                headers.append(header_inputs[0].attrib["value"])
            else:
                img_els = header.css("img")
                if img_els:
                    headers.append(img_els[0].attrib.get("alt", ""))
                else:
                    headers.append("")

        for row in events_table.css("tr.rgRow, tr.rgAltRow"):
            try:
                data = defaultdict(lambda: None)
                for header, field in zip(headers, row.css("td")):
                    if header == "Meeting Location":
                        data["Location Main"], data["Location Notes"] = (
                            self._parse_location_cell(field)
                        )
                    field_text = (
                        " ".join(field.css("*::text").extract())
                        .replace("&nbsp;", " ")
                        .strip()
                    )
                    url = None
                    if len(field.css("a")) > 0:
                        link_el = field.css("a")[0]
                        if "onclick" in link_el.attrib and link_el.attrib[
                            "onclick"
                        ].startswith(("radopen('", "window.open", "OpenTelerikWindow")):
                            url = response.urljoin(
                                link_el.attrib["onclick"].split("'")[1]
                            )
                        elif "href" in link_el.attrib:
                            url = response.urljoin(link_el.attrib["href"])
                    if url:
                        if "View.ashx?M=IC" in url:
                            header = "iCalendar"
                            value = {"url": url}
                        else:
                            value = {"label": field_text, "url": url}
                    else:
                        value = field_text

                    data[header] = value

                ical_url = data.get("iCalendar", {}).get("url")
                if ical_url is None or ical_url in self._scraped_urls:
                    continue
                else:
                    self._scraped_urls.add(ical_url)
                events.append(dict(data))
            except Exception:
                self.logger.exception(f"Failed to parse row: {row.get()}")

        self._rows_parsed += len(events)
        return events

    def _parse_location_cell(self, field):
        """
        Split a "Meeting Location" cell into its main line(s) and the italic
        notes below it, keeping line breaks so the text can be parsed.
        Cell markup: <font>Main location<br><em>Notes</em></font>
        """
        container = (field.css("font") or [field])[0]
        main = self._text_with_breaks(container, skip_em=True)
        notes = "\n".join(
            self._text_with_breaks(em, skip_em=False) for em in container.css("em")
        )
        return main.replace("\xa0", " ").strip(), notes.replace("\xa0", " ").strip()

    def _text_with_breaks(self, node, skip_em):
        """Extract a node's text, turning <br> tags into line breaks."""
        parts = []
        for child in node.xpath("./node()"):
            tag = child.xpath("name()").get()
            if not tag:
                parts.append(child.get())
            elif tag == "br":
                parts.append("\n")
            elif tag == "em" and skip_em:
                continue
            else:
                parts.append(self._text_with_breaks(child, skip_em))
        return "".join(parts)

    def _clean_text(self, text):
        """Collapse whitespace (including non-breaking spaces)."""
        return re.sub(r"\s+", " ", (text or "").replace("\xa0", " ")).strip()

    def _clean_address(self, address, following_text=""):
        address = self._clean_text(address).strip(" ,;.")
        address = re.sub(r"\s*;\s*", ", ", address)
        if not HAS_CITY_RE.search(address):
            # City/state/zip is sometimes on its own line after a suite or floor
            city_match = CITY_LINE_RE.search(following_text)
            city = (
                self._clean_text(city_match.group(0))
                if city_match
                else "Kansas City, MO"
            )
            address += f", {city}"
        return address

    def _clean_segment(self, segment):
        segment = self._clean_text(segment)
        previous = None
        while previous != segment:
            previous = segment
            segment = SEGMENT_PREFIX_RE.sub("", segment).strip(" .:-–/")
            segment = LOWERCASE_THE_RE.sub("", segment)
        segment = re.sub(
            r"\s+and\s+(?:virtual|via|remotely)\w*\b.*$", "", segment, flags=re.I
        )
        # drop unbalanced parentheses left over from splitting
        if segment.count("(") != segment.count(")"):
            segment = segment.replace("(", "").replace(")", "").strip()
        return segment

    def _venue_segments(self, text, require_venue):
        """Split text into venue-like segments, dropping joining instructions."""
        segments = []
        for segment in SEGMENT_SPLIT_RE.split(text):
            segment = self._clean_segment(segment)
            if (
                not segment
                or len(segment) > 80
                or CITY_STATE_RE.match(segment)
                or not re.search(r"[A-Za-z]", segment)
                or not re.search(r"[A-Z0-9]", segment)
                or STRONG_NOISE_RE.search(segment)
                or segment in segments
            ):
                continue
            has_venue = bool(VENUE_RE.search(segment))
            if WEAK_NOISE_RE.search(segment) and not has_venue:
                continue
            if require_venue and not has_venue:
                continue
            segments.append(segment)
        return segments

    def _parse_location_text(self, text):
        """
        Parse a free-text Legistar "Meeting Location" value into a location dict.
        Returns None when the text contains no usable location information.
        """
        if not text or not self._clean_text(text):
            return None
        is_virtual = bool(VIRTUAL_RE.search(text))
        text = URL_RE.sub(" ", text.replace("\xa0", " "))
        text = re.sub(r"City\s*\n\s*Hall", "City Hall", text)
        text = BROKEN_LINE_RE.sub(r"\1 ", text)

        address_match = ADDRESS_RE.search(text)
        if address_match:
            before = self._venue_segments(text[: address_match.start()], False)[-3:]
            after = self._venue_segments(text[address_match.end() :], True)
            name = ", ".join((before + [s for s in after if s not in before])[:3])
            address = self._clean_address(
                address_match.group(0), text[address_match.end() :]
            )
            return {"name": name, "address": address}

        segments = self._venue_segments(text, False)
        if not any(VENUE_RE.search(s) for s in segments):
            segments = []
        name = ", ".join(segments[:3])

        if CITY_HALL_RE.search(text):
            if "city hall" not in name.lower():
                name = f"{name}, City Hall" if name else "City Hall"
            return {"name": name, "address": CITY_HALL_ADDRESS}
        if name:
            return {"name": name, "address": ""}
        if is_virtual:
            return dict(VIRTUAL_LOCATION)
        return None

    def _get_event_title(self, event):
        """Extract the Legistar body name from event data."""
        if isinstance(event.get("Name"), dict):
            return event["Name"].get("label", "")
        return event.get("Name", "")

    def _is_agency_match(self, event):
        """Check if this event belongs to one of this agency's bodies."""
        title = self._clean_text(self._get_event_title(event))
        return title in {self._clean_text(body) for body in self.bodies}

    def _get_location_text(self, event):
        """Full location text (main line and notes) as a single string."""
        if event.get("Location Main") is not None:
            parts = [event.get("Location Main"), event.get("Location Notes")]
            return self._clean_text(" ".join(p for p in parts if p))
        meeting_location = event.get("Meeting Location") or ""
        if isinstance(meeting_location, dict):
            meeting_location = meeting_location.get("label", "")
        return self._clean_text(meeting_location)

    def _parse_location(self, event):
        """
        Parse the location from the main line, falling back to the notes when
        the main line has no physical location (e.g. empty or "Virtual").
        """
        main = event.get("Location Main")
        notes = event.get("Location Notes")
        if main is None and notes is None:
            main = self._get_location_text(event)
        main_location = self._parse_location_text(main)
        if main_location and main_location != VIRTUAL_LOCATION:
            if not main_location["address"]:
                # A named venue whose street address is in the notes
                notes_location = self._parse_location_text(notes)
                if notes_location and notes_location["address"]:
                    return {
                        "name": main_location["name"],
                        "address": notes_location["address"],
                    }
            return main_location
        notes_location = self._parse_location_text(notes)
        if notes_location and notes_location != VIRTUAL_LOCATION:
            return notes_location
        return main_location or notes_location or dict(TBD_LOCATION)

    def legistar_start(self, item):
        """Use midnight as the meeting time when none is listed, and skip a row whose
        date isn't a real date (e.g. "TBD"), which would make the core raise and stop
        the rest of the page."""
        start_date = item.get("Meeting Date")
        if not start_date:
            return None
        try:
            datetime.strptime(start_date, "%m/%d/%Y")
        except ValueError:
            self.logger.warning(
                "Skipping %s row with invalid Meeting Date %r",
                self._get_event_title(item),
                start_date,
            )
            return None
        if not item.get("Meeting Time"):
            item = {**item, "Meeting Time": "12:00 AM"}
        return super().legistar_start(item)

    def legistar_source(self, item):
        """The meeting's detail page. The core checks the body name first, and on
        this calendar that is always a link to the body's page."""
        details = item.get("Meeting Details")
        if isinstance(details, dict) and details.get("url"):
            return details["url"]
        return super().legistar_source(item)

    def parse_legistar(self, events):
        """Parse events from Legistar calendar, filtering by agency bodies."""
        for event in events:
            if not self._is_agency_match(event):
                continue

            start = self.legistar_start(event)
            if not start:
                continue

            # The same meeting can be listed under an old and a new body name
            if start in self._scraped_starts:
                continue
            self._scraped_starts.add(start)

            location_text = self._get_location_text(event)

            meeting = Meeting(
                title=self.agency,
                description=location_text,
                classification=self.classification,
                start=start,
                end=None,
                all_day=False,
                closed_to_public=bool(CLOSED_RE.search(location_text)),
                time_notes=self.time_notes,
                location=self._parse_location(event),
                links=self.legistar_links(event),
                source=self.legistar_source(event),
            )

            # The clerk sometimes marks a cancellation with "Canceled" as the time.
            # The location text is checked here instead of through the description,
            # so the rescheduled exceptions apply to it.
            status_text = RESCHEDULED_EVENT_RE.sub(
                "", f"{location_text} {event.get('Meeting Time') or ''}"
            )
            meeting["status"] = self._get_status(
                {**meeting, "description": ""}, text=status_text
            )
            meeting["id"] = self._get_id(meeting)

            self._meetings_parsed += 1
            yield meeting
