import json
import logging
import re
from datetime import datetime
from os.path import dirname, join
from unittest.mock import MagicMock

import pytest
from city_scrapers_core.constants import (
    CANCELLED,
    CITY_COUNCIL,
    COMMISSION,
    PASSED,
    TENTATIVE,
)
from freezegun import freeze_time
from scrapy import Request, signals
from scrapy.http import HtmlResponse
from twisted.python.failure import Failure

from city_scrapers.mixins.kancit_missouricity import (
    CITY_HALL_ADDRESS,
    KancitMissouricitySourceError,
)
from city_scrapers.spiders import kancit_missouricity

KancitCouncilSpider = kancit_missouricity.KancitSpider034
KancitParksSpider = kancit_missouricity.KancitSpider148


def load_events(filename):
    with open(join(dirname(__file__), "files", filename), "r", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="module")
def council_events():
    """Council rows from kansascity.legistar.com, January 2026."""
    return load_events("kancit_council.json")


@pytest.fixture(scope="module")
def parks_events():
    """Parks Board rows from kansascity.legistar.com under its old ("(inactive)")
    and new body names, including the 6/9/2026 meeting listed under both, plus an
    unrelated body on the same date as one of them."""
    return load_events("kancit_parks.json")


@pytest.fixture(scope="module")
def parsed_items(council_events):
    with freeze_time("2026-03-01"):
        return list(KancitCouncilSpider().parse_legistar(council_events))


@pytest.fixture(scope="module")
def parks_items(parks_events):
    # Date the rows were taken from the live calendar: three past, one upcoming
    with freeze_time("2026-11-30"):
        return list(KancitParksSpider().parse_legistar(parks_events))


@pytest.fixture(scope="module")
def spider():
    """A spider for calling parsing helpers directly."""
    return KancitCouncilSpider()


def legistar_id(event):
    return re.search(r"ID=(\d+)", event["iCalendar"]["url"]).group(1)


def test_count(parsed_items):
    assert len(parsed_items) == 3


def test_title(parsed_items):
    assert parsed_items[0]["title"] == "Council"


def test_description(parsed_items):
    assert parsed_items[0]["description"] == (
        "Council Chambers Webinar Link: https://us02web.zoom.us/s/89195928794"
    )


def test_start(parsed_items):
    assert [item["start"] for item in parsed_items] == [
        datetime(2026, 1, 29, 14, 0),
        datetime(2026, 1, 15, 14, 0),
        datetime(2026, 1, 8, 14, 0),
    ]


def test_end(parsed_items):
    assert parsed_items[0]["end"] is None


def test_time_notes(parsed_items, parks_items):
    expected = "Please check the meeting attachment for meeting location details."
    assert parsed_items[0]["time_notes"] == expected
    assert {item["time_notes"] for item in parks_items} == {expected}


def test_id(parsed_items):
    assert parsed_items[0]["id"] == "kancit_034/202601291400/x/council"


def test_status(parsed_items):
    assert {item["status"] for item in parsed_items} == {PASSED}


def test_location(parsed_items):
    assert parsed_items[0]["location"] == {
        "name": "Council Chambers, City Hall",
        "address": CITY_HALL_ADDRESS,
    }


def test_source(parsed_items):
    assert parsed_items[0]["source"] == (
        "https://kansascity.legistar.com/MeetingDetail.aspx?ID=1379720"
        "&GUID=A619F104-1C50-40A8-997B-2F3EEDCA3CD2&Options=info|&Search="
    )


def test_source_without_meeting_details():
    """Without a detail link, the source falls back to the body's page."""
    row = {**council_row(), "Meeting Details": "Meeting\u00a0details"}
    [item] = parse_rows(row)
    assert item["source"] == "https://kansascity.legistar.com/x"


def test_links(parsed_items):
    query = "ID=1379720&GUID=A619F104-1C50-40A8-997B-2F3EEDCA3CD2"
    assert parsed_items[0]["links"] == [
        {
            "href": f"https://kansascity.legistar.com/View.ashx?M=A&{query}",
            "title": "Agenda",
        },
        {
            "href": f"https://kansascity.legistar.com/View.ashx?M=M&{query}",
            "title": "Minutes",
        },
        {
            "href": (
                "https://kansascity.legistar.com/Video.aspx?Mode=Granicus"
                "&ID1=14311&Mode2=Video"
            ),
            "title": "Video",
        },
    ]


def test_classification(parsed_items):
    assert parsed_items[0]["classification"] == CITY_COUNCIL


def test_all_day(parsed_items, parks_items):
    assert all(item["all_day"] is False for item in parsed_items + parks_items)


def test_no_time_starts_at_midnight():
    [item] = parse_rows(council_row(date="1/16/2026", time=""))
    assert item["start"] == datetime(2026, 1, 16, 0, 0)


def test_empty_location():
    [item] = parse_rows(council_row(main="", notes=""))
    assert item["location"] == {"name": "TBD", "address": ""}
    assert item["description"] == ""


# Agency whose meetings are split between an old and a new body name


def test_parks_matches_all_bodies(parks_events):
    """Rows under the old and new names match; the unrelated body doesn't."""
    parks = KancitParksSpider()
    matched = [legistar_id(e) for e in parks_events if parks._is_agency_match(e)]
    assert matched == ["1473303", "1464334", "1435931", "1422652", "1422651"]


def test_parks_matches_double_spaced_name(parks_events):
    old_name_row = parks_events[1]
    double_spaced = {
        **old_name_row,
        "Name": {
            **old_name_row["Name"],
            "label": "Parks & Recreation Board of Commissioners  (inactive)",
        },
    }
    assert KancitParksSpider()._is_agency_match(double_spaced)


def test_parks_dedupes_same_meeting_under_two_names(parks_events):
    """Rows 1422652 (new name) and 1422651 (old name) both match and share a start,
    so only the first one is emitted."""
    june_rows = parks_events[-2:]
    assert [e["Name"]["label"] for e in june_rows] == [
        "Parks and Recreation Board of Commissioners",
        "Parks & Recreation Board of Commissioners (inactive)",
    ]
    assert [e["Meeting Date"] for e in june_rows] == ["6/9/2026", "6/9/2026"]
    with freeze_time("2026-11-30"):
        items = list(KancitParksSpider().parse_legistar(june_rows))
    assert len(items) == 1
    assert items[0]["start"] == datetime(2026, 6, 9, 12, 30)
    assert [link["href"] for link in items[0]["links"]] == [
        "https://kansascity.legistar.com/View.ashx?M=A&ID=1422652"
        "&GUID=EE49BD36-936B-4195-A33D-E043138EAC25"
    ]


def test_parks_items(parks_items):
    # Five rows match the agency and one is a duplicate, so four are emitted
    assert [item["start"] for item in parks_items] == [
        datetime(2026, 12, 8, 12, 30),
        datetime(2026, 11, 17, 17, 0),
        datetime(2026, 8, 11, 14, 0),
        datetime(2026, 6, 9, 12, 30),
    ]


def test_parks_title_is_agency(parks_items):
    assert {item["title"] for item in parks_items} == {
        "Parks and Recreation Board of Commissioners"
    }


def test_parks_id(parks_items):
    assert parks_items[-1]["id"] == (
        "kancit_148/202606091230/x/parks_and_recreation_board_of_commissioners"
    )


def test_parks_location(parks_items):
    trafficway = {
        "name": "",
        "address": "4600 East 63rd Trafficway, Kansas City, MO",
    }
    assert parks_items[0]["location"] == trafficway
    # "Virtual" in the main line, the building in the notes
    assert parks_items[1]["location"] == {
        "name": "Parks and Recreation Administration Building",
        "address": "4600 E. 63rd Street, Kansas City, Missouri 64130",
    }
    assert parks_items[2]["location"] == trafficway


def test_parks_description(parks_items):
    assert parks_items[2]["description"] == (
        "4600 East 63rd Trafficway Included: 12:30 PM Workshop"
    )


def test_parks_status(parks_items):
    assert [item["status"] for item in parks_items] == [
        TENTATIVE,
        PASSED,
        PASSED,
        PASSED,
    ]


def test_parks_classification(parks_items):
    assert parks_items[0]["classification"] == COMMISSION


# Location cell markup and parser


def test_parse_location_cell(spider):
    html = (
        "<table><tr><td><font face='Tahoma' size='2'>City Hall<br>"
        "414 E 12th Street<br>4th Floor, Suite 404<br>Kansas City, MO 64106"
        "<br><em>Join: <a href='https://zoom.us/j/1'>https://zoom.us/j/1</a>"
        "</em></font></td></tr></table>"
    )
    response = HtmlResponse(
        url="https://kansascity.legistar.com", body=html, encoding="utf-8"
    )
    main, notes = spider._parse_location_cell(response.css("td")[0])
    assert (
        main
        == "City Hall\n414 E 12th Street\n4th Floor, Suite 404\nKansas City, MO 64106"
    )  # noqa
    assert notes == "Join: https://zoom.us/j/1"
    assert spider._parse_location_text(main) == {
        "name": "City Hall, 4th Floor, Suite 404",
        "address": "414 E 12th Street, Kansas City, MO 64106",
    }


@pytest.mark.parametrize(
    "text,expected",
    [
        ("", None),
        ("CANCELLED", None),
        ("Closed Meeting", None),
        ("https://kcmo.gov/cpc", None),
        ("Web Conference Meeting", {"name": "Virtual", "address": ""}),
        (
            "https://us02web.zoom.us/j/84530222968",
            {"name": "Virtual", "address": ""},
        ),
        (
            "10th Floor Committee Room, City Hall",
            {
                "name": "10th Floor Committee Room, City Hall",
                "address": CITY_HALL_ADDRESS,
            },  # noqa
        ),
        (
            "1125 Locust Street",
            {"name": "", "address": "1125 Locust Street, Kansas City, MO"},
        ),
        (
            "Century Towers, Suite 2106 (Conference Room B), located at 635 Woodland Ave and via Microsoft Teams.",  # noqa
            {
                "name": "Century Towers, Suite 2106 (Conference Room B)",
                "address": "635 Woodland Ave, Kansas City, MO",
            },
        ),
        (
            "The hearing will be hybrid, both in-person at City Hall, 414 East 12th Street, 10th floor Council\nCommittee Room, Kansas City, Missouri and virtually via Zoom.",  # noqa
            {
                "name": "City Hall, 10th floor Council Committee Room",
                "address": "414 East 12th Street, Kansas City, Missouri",
            },
        ),
        (
            "KCPD Headquarters, Community Room, 1125 Locust Street,\nKansas City",
            {
                "name": "KCPD Headquarters, Community Room",
                "address": "1125 Locust Street, Kansas City",
            },
        ),
        (
            "Tuesday, June 9, 2026\n4600 East 63rd Trafficway",
            {"name": "", "address": "4600 East 63rd Trafficway, Kansas City, MO"},
        ),
        (
            "Kansas City, Health Department\nWatson (Multipurpose Room)",
            {"name": "Health Department, Watson (Multipurpose Room)", "address": ""},
        ),
        (
            "Lobby 2200, Board Room 2212 at the Convention Center",
            {
                "name": "Lobby 2200, Board Room 2212 at the Convention Center",
                "address": "",
            },
        ),
        # "Dr." at the start of a street name is not the suffix "Drive"
        (
            "KANSAS CITY ELECTION BOARD OFFICE, 4407 DR. MARTIN LUTHER KING, JR., "
            "BLVD., (THE SHOPS ON BLUE PARKWAY), KANSAS CITY, MO 64130.",
            {
                "name": "KANSAS CITY ELECTION BOARD OFFICE",
                "address": "4407 DR. MARTIN LUTHER KING, JR., BLVD, "
                "KANSAS CITY, MO 64130",
            },
        ),
        (
            "National WWI Museum and Memorial, 2 Memorial Drive",
            {
                "name": "National WWI Museum and Memorial",
                "address": "2 Memorial Drive, Kansas City, MO",
            },
        ),
        # A date number followed by a suffix-like word is not an address
        (
            "SEPTEMBER   19    PLAZA LIBRARY -5 PM - 8 PM TRUMAN AUDITORIUM "
            "4801 MAIN STREET KANSAS CITY, MO 64112",
            {"name": "", "address": "4801 MAIN STREET KANSAS CITY, MO 64112"},
        ),
    ],
)
def test_parse_location_text(text, expected, spider):
    assert spider._parse_location_text(text) == expected


@pytest.mark.parametrize(
    "main,notes,expected",
    [
        # A named venue whose street address is only in the notes
        (
            "Parks and Recreation Administration Building",
            "4600 East 63rd Trafficway",
            {
                "name": "Parks and Recreation Administration Building",
                "address": "4600 East 63rd Trafficway, Kansas City, MO",
            },
        ),
        (
            "4th Floor, Suite 404",
            "City Hall - CREO Department",
            {"name": "4th Floor, Suite 404", "address": CITY_HALL_ADDRESS},
        ),
        # A complete main location is kept ahead of virtual joining notes
        (
            "1125 Locust Street",
            "Webinar Link: https://us02web.zoom.us/j/84530222968",
            {"name": "", "address": "1125 Locust Street, Kansas City, MO"},
        ),
        # A name-only location stays as is when the notes have no address
        (
            "Health Department",
            "https://us02web.zoom.us/j/84530222968",
            {"name": "Health Department", "address": ""},
        ),
    ],
)
def test_parse_location_uses_notes_address(main, notes, expected, spider):
    event = {"Location Main": main, "Location Notes": notes}
    assert spider._parse_location(event) == expected


def council_row(date="1/16/2026", time="9:00 AM", main="", notes=""):
    """A calendar row for the Council spider."""
    return {
        "Name": {"label": "Council", "url": "https://kansascity.legistar.com/x"},
        "Meeting Date": date,
        "Meeting Time": time,
        "Location Main": main,
        "Location Notes": notes,
        "iCalendar": {"url": "https://kansascity.legistar.com/View.ashx?M=IC&ID=1"},
    }


def parse_rows(*rows):
    with freeze_time("2026-03-01"):
        return list(KancitCouncilSpider().parse_legistar(list(rows)))


def test_closed_to_public_default(parsed_items, parks_items):
    assert all(item["closed_to_public"] is False for item in parsed_items)
    assert all(item["closed_to_public"] is False for item in parks_items)


@pytest.mark.parametrize(
    "main,notes,expected",
    [
        ("Closed Meeting", "Claims Subcommittee", True),
        ("Video Conference", "Claims Subcommittee - Closed meeting", True),
        ("", "CLOSED SESSION", True),
        ("Virtual Closed Session", "Video Conference", True),
        (
            "",
            "Notice is hereby given that the Claims Subcommittee, having duly "
            "voted to close its meeting, as authorized by Section 610.021",
            True,
        ),
        # Notes on an open meeting that may have a closed part
        (
            "11th Floor Conference Room",
            "Any closed session may be held via teleconference. "
            "Link for Open Meeting Microsoft Teams",
            False,
        ),
        (
            "In-person Location: City Hall, 15th Floor Committee Room",
            "Virtual Location for Closed Session: https://zoom.us/j/1",
            False,
        ),
        ("Virtual Meeting", "You may join through the enclosed link", False),
        ("1100 Walnut St", "EXECUTIVE COMMITTEE MEETING", False),
    ],
)
def test_closed_to_public(main, notes, expected):
    [item] = parse_rows(council_row(main=main, notes=notes))
    assert item["closed_to_public"] is expected


def test_canceled_meeting_time_marks_cancelled():
    [item] = parse_rows(council_row(time="Canceled", main="11th Floor Conference room"))
    assert item["status"] == CANCELLED
    assert item["start"] == datetime(2026, 1, 16, 0, 0)


@pytest.mark.parametrize(
    "main,notes,expected",
    [
        # The new occurrence of a moved meeting
        (
            "Senior Citizens Advisory Council Announces Rescheduled Christmas Luncheon",
            "",
            TENTATIVE,
        ),  # noqa
        ("City Hall", "Rescheduled from 1/9/2026", TENTATIVE),
        ("Rescheduled Meeting", "26th Floor, Council Chamber", TENTATIVE),
        # Notices that this meeting is off
        ("26th Floor, Council Chamber", "CANCELLED", CANCELLED),
        ("City Hall", "Meeting rescheduled to 2/1/2026", CANCELLED),
        ("City Hall", "This meeting has been rescheduled", CANCELLED),
        ("City Hall", "Meeting Rescheduled due to weather", CANCELLED),
        ("City Hall", "Rescheduled February 3, 2026", CANCELLED),
        ("City Hall", "RESCHEDULED", CANCELLED),
        ("City Hall", "Rescheduled from 1/9/2026 to 1/23/2026", CANCELLED),
        ("City Hall", "Postponed", CANCELLED),
    ],
)
def test_status_from_location(main, notes, expected):
    with freeze_time("2026-01-01"):
        [item] = KancitCouncilSpider().parse_legistar(
            [council_row(main=main, notes=notes)]
        )
    assert item["status"] == expected
    # The full text is kept in the description
    assert item["description"] == " ".join(p for p in [main, notes] if p)


@pytest.mark.parametrize("time", ["", "9:00 AM"])
def test_invalid_date_skips_row_and_keeps_page(time, caplog):
    """A row whose date isn't a real date is logged and skipped, and the rows and
    next-page request after it are still yielded."""
    pager = KancitCouncilSpider()
    next_page = Request(CALENDAR_URL, callback=pager._parse_legistar_events_page)
    pager._parse_legistar_events = lambda response: [
        council_row(date="TBD", time=time),
        council_row(date="1/23/2026", time="2:00 PM"),
    ]
    pager._parse_next_page = lambda response: iter([next_page])
    response = HtmlResponse(url=CALENDAR_URL, body=b"", encoding="utf-8")
    with freeze_time("2026-03-01"), caplog.at_level(logging.WARNING):
        output = list(pager._parse_legistar_events_page(response))
    assert [o["start"] for o in output if not isinstance(o, Request)] == [
        datetime(2026, 1, 23, 14, 0)
    ]
    assert isinstance(output[-1], Request)
    assert output[-1].url == next_page.url
    assert "invalid Meeting Date 'TBD'" in caplog.text


# Error reporting

CALENDAR_URL = "https://kansascity.legistar.com/Calendar.aspx"


def reported_errors(spider):
    """The exceptions the spider sent through Scrapy's spider_error signal,
    which scrapy_sentry_errors forwards to Sentry in production."""
    return [
        c.kwargs["failure"].value
        for c in spider.crawler.signals.send_catch_log.call_args_list
        if c.kwargs.get("signal") is signals.spider_error
    ]


def closed_spider(failed_requests=0, rows_parsed=0, reason="finished"):
    """A spider with a mock crawler, closed after a run with these counts."""
    closed = KancitCouncilSpider()
    closed.crawler = MagicMock()
    closed._failed_requests = failed_requests
    closed._rows_parsed = rows_parsed
    closed._on_spider_closed(closed, reason)
    return closed


def test_failed_request_is_counted_and_logged(caplog):
    failing = KancitCouncilSpider()
    with caplog.at_level(logging.WARNING):
        failing._handle_error(Failure(Exception("503 Service Unavailable")))
    assert failing._failed_requests == 1
    assert "Legistar request failed" in caplog.text


def test_blocked_run_reports_one_error():
    closed = closed_spider(failed_requests=2)
    errors = reported_errors(closed)
    assert len(errors) == 1
    assert isinstance(errors[0], KancitMissouricitySourceError)
    assert str(errors[0]) == (
        "kancit_034 (Council): 2 failed request(s); 0 calendar rows parsed "
        "(finish_reason=finished, meetings=0)"
    )
    closed.crawler.stats.inc_value.assert_called_once_with(
        "spider_exceptions/KancitMissouricitySourceError", spider=closed
    )


def test_failed_requests_reported_even_with_rows():
    errors = reported_errors(closed_spider(failed_requests=1, rows_parsed=500))
    assert [str(e) for e in errors] == [
        "kancit_034 (Council): 1 failed request(s) "
        "(finish_reason=finished, meetings=0)"
    ]


def test_good_run_reports_nothing():
    # An agency with no meetings is fine as long as the calendar had rows
    assert reported_errors(closed_spider(rows_parsed=500)) == []


def test_empty_calendar_not_reported_when_run_was_stopped():
    assert reported_errors(closed_spider(reason="shutdown")) == []


def test_rows_and_meetings_are_counted(parks_events):
    counted = KancitParksSpider()
    with freeze_time("2026-03-01"):
        meetings = list(counted.parse_legistar(parks_events))
    assert counted._meetings_parsed == len(meetings) == 4

    html = (
        "<table class='rgMasterTable' id='ctl00_gridCalendar_ctl00'><thead><tr>"
        "<th class='rgHeader'>Name</th><th class='rgHeader'>Meeting Date</th>"
        "<th class='rgHeader'></th></tr></thead><tbody>"
        "<tr class='rgRow'><td>Council</td><td>1/16/2026</td>"
        "<td><a href='View.ashx?M=IC&amp;ID=1'>iCal</a></td></tr>"
        "<tr class='rgAltRow'><td>Parks Board</td><td>1/17/2026</td>"
        "<td><a href='View.ashx?M=IC&amp;ID=2'>iCal</a></td></tr>"
        "</tbody></table>"
    )
    response = HtmlResponse(url=CALENDAR_URL, body=html, encoding="utf-8")
    assert len(counted._parse_legistar_events(response)) == 2
    assert counted._rows_parsed == 2


def test_requests_have_errback():
    requester = KancitCouncilSpider()
    start = next(iter(requester.start_requests()))
    assert start.errback == requester._handle_error
    assert start.callback == requester.parse

    body = (
        b'<input name="__VIEWSTATE" value="x">'
        b'<input name="__EVENTVALIDATION" value="y">'
    )
    response = HtmlResponse(url=CALENDAR_URL, body=body, encoding="utf-8")
    with freeze_time("2026-03-01"):
        years = list(requester.parse(response))
    assert len(years) == 7  # 2020 through 2026
    assert all(r.errback == requester._handle_error for r in years)


def test_next_page_requests_have_errback(council_events):
    pager = KancitCouncilSpider()
    next_page = Request(CALENDAR_URL, callback=pager._parse_legistar_events_page)
    pager._parse_legistar_events = lambda response: council_events
    pager._parse_next_page = lambda response: iter([next_page])
    response = HtmlResponse(url=CALENDAR_URL, body=b"", encoding="utf-8")
    with freeze_time("2026-03-01"):
        output = list(pager._parse_legistar_events_page(response))
    requests = [o for o in output if isinstance(o, Request)]
    assert len(output) == 4  # 3 meetings and the next page
    assert len(requests) == 1
    assert requests[0].errback == pager._handle_error
