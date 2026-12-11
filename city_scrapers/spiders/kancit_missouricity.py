from city_scrapers_core.constants import (
    BOARD,
    CITY_COUNCIL,
    COMMISSION,
    COMMITTEE,
    NOT_CLASSIFIED,
)

from city_scrapers.mixins.kancit_missouricity import KancitMissouricityMixin

# Configuration for each spider - 195 bodies from the Kansas City calendar
# Source: https://kansascity.legistar.com/Calendar.aspx (committee filter dropdown)
# `bodies` lists every Legistar body name whose meetings belong to the agency.
# The clerk relabels retired body names with "(inactive)" but some still receive
# meetings, so both the current and the relabeled names may be listed.
spider_configs = [
    {
        "class_name": "KancitSpider001",
        "name": "kancit_001",
        "agency": "1200 Main South Loop Community Improvement District",
        "bodies": [
            "1200 Main South Loop Community Improvement District",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider002",
        "name": "kancit_002",
        "agency": "18th and Vine Development Policy Committee",
        "bodies": [
            "18th and Vine Development Policy Committee (inactive)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider003",
        "name": "kancit_003",
        "agency": "Air Quality Appeals Board",
        "bodies": [
            "Air Quality Appeals Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider004",
        "name": "kancit_004",
        "agency": "Airport Committee",
        "bodies": [
            "Airport Committee (inactive)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider005",
        "name": "kancit_005",
        "agency": "Alcohol Beverage Advisory Board",
        "bodies": [
            "Alcohol Beverage Advisory Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider006",
        "name": "kancit_006",
        "agency": "Alternatives to Incarceration Commission",
        "bodies": [
            "Alternatives to Incarceration Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider007",
        "name": "kancit_007",
        "agency": "Architect and Engineering Selection Committee",
        "bodies": [
            "Architect and Engineering Selection Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider008",
        "name": "kancit_008",
        "agency": "Arterial Impact Fee Committee - District G",
        "bodies": [
            "Arterial Impact Fee Committee - District G",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider009",
        "name": "kancit_009",
        "agency": "Arterial Street Impact Fee Airport District A",
        "bodies": [
            "Arterial Street Impact Fee Airport District A",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider010",
        "name": "kancit_010",
        "agency": "Arterial Street Impact Line Creek District E",
        "bodies": [
            "Arterial Street Impact Line Creek District E",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider011",
        "name": "kancit_011",
        "agency": "Bicycle and Pedestrian Advisory Committee",
        "bodies": [
            "Bicycle and Pedestrian Advisory Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider012",
        "name": "kancit_012",
        "agency": "Board of Police Commissioners",
        "bodies": [
            "Board of Police Commissioners",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider013",
        "name": "kancit_013",
        "agency": "Board of Trustees of City Trusts",
        "bodies": [
            "Board of Trustees of City Trusts",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider014",
        "name": "kancit_014",
        "agency": "Board of Zoning Adjustment",
        "bodies": [
            "Board of Zoning Adjustment",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider015",
        "name": "kancit_015",
        "agency": "Bond Financial Advisory Committee",
        "bodies": [
            "Bond Financial Advisory Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider016",
        "name": "kancit_016",
        "agency": "Brownfields Commission",
        "bodies": [
            "Brownfields Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider017",
        "name": "kancit_017",
        "agency": "Budget and Audit Committee",
        "bodies": [
            "Budget and Audit Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider018",
        "name": "kancit_018",
        "agency": "Business Session",
        "bodies": [
            "Business Session",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider019",
        "name": "kancit_019",
        "agency": "Candidate Forum Meeting(s)",
        "bodies": [
            "Candidate Forum Meeting(s) (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider020",
        "name": "kancit_020",
        "agency": "Central City Economic Development Sales Tax Board",
        "bodies": [
            "Central City Economic Development Sales Tax Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider021",
        "name": "kancit_021",
        "agency": "Charter Review Commission",
        "bodies": [
            "Charter Review Commission (inactive)",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider022",
        "name": "kancit_022",
        "agency": "Citizen's Commission on Municipal Revenue",
        "bodies": [
            "Citizen's Commission on Municipal Revenue",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider023",
        "name": "kancit_023",
        "agency": "City Clerk",
        "bodies": [
            "City Clerk (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider024",
        "name": "kancit_024",
        "agency": "City Council Business Session",
        "bodies": [
            "City Council Business Session",
        ],
        "classification": CITY_COUNCIL,
    },
    {
        "class_name": "KancitSpider025",
        "name": "kancit_025",
        "agency": "City Market Oversight Committee",
        "bodies": [
            "City Market Oversight Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider026",
        "name": "kancit_026",
        "agency": "City Operations Committee",
        "bodies": [
            "City Operations Committee (inactive)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider027",
        "name": "kancit_027",
        "agency": "City Plan Commission",
        "bodies": [
            "City Plan Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider028",
        "name": "kancit_028",
        "agency": "City's Risk Management Committee's Claims Subcommittee",
        "bodies": [
            "City's Risk Management Committee's Claims Subcommittee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider029",
        "name": "kancit_029",
        "agency": "Civil Rights and Equal Opportunity (CREO) Department",
        "bodies": [
            "Civil Rights and Equal Opportunity (CREO) Department",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider030",
        "name": "kancit_030",
        "agency": "Community Engagement",
        "bodies": [
            "Community Engagement",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider031",
        "name": "kancit_031",
        "agency": "Construction Workforce Board",
        "bodies": [
            "Construction Workforce Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider032",
        "name": "kancit_032",
        "agency": "Convention Hotel Steering Committee",
        "bodies": [
            "Convention Hotel Steering Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider033",
        "name": "kancit_033",
        "agency": "Convention Management Advisory Authority",
        "bodies": [
            "Convention Management Advisory Authority",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider034",
        "name": "kancit_034",
        "agency": "Council",
        "bodies": [
            "Council",
        ],
        "classification": CITY_COUNCIL,
    },
    {
        "class_name": "KancitSpider035",
        "name": "kancit_035",
        "agency": "Crossroads Arts Advisory Committee PIEA",
        "bodies": [
            "Crossroads Arts Advisory Committee PIEA",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider036",
        "name": "kancit_036",
        "agency": "Crossroads Community Improvement District",
        "bodies": [
            "Crossroads Community Improvement District",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider037",
        "name": "kancit_037",
        "agency": "Deferred Compensation Plan Board",
        "bodies": [
            "Deferred Compensation Plan Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider038",
        "name": "kancit_038",
        "agency": "Dog Park Master Plan Task Force",
        "bodies": [
            "Dog Park Master Plan Task Force",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider039",
        "name": "kancit_039",
        "agency": "Downtown Economic Stimulus Authority",
        "bodies": [
            "Downtown Economic Stimulus Authority",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider040",
        "name": "kancit_040",
        "agency": "Downtown Transportation Development District (TDD)",
        "bodies": [
            "Downtown Transportation Development District (TDD)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider041",
        "name": "kancit_041",
        "agency": "Economic Development Committee",
        "bodies": [
            "Economic Development Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider042",
        "name": "kancit_042",
        "agency": "Economic Development Corporation",
        "bodies": [
            "Economic Development Corporation",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider043",
        "name": "kancit_043",
        "agency": "Economic Development Corporation Board of Directors",
        "bodies": [
            "Economic Development Corporation Board of Directors",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider045",
        "name": "kancit_045",
        "agency": "Emergency Medical Services Coordination Committee (EMSCC)",
        "bodies": [
            "Emergency Medical Services Coordination Committee (EMSCC)",
            "Emergency Medical Services Coordinating Committee (inactive)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider046",
        "name": "kancit_046",
        "agency": "Emerging Technology Board",
        "bodies": [
            "Emerging Technology Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider047",
        "name": "kancit_047",
        "agency": "Employee Retirement System Board of Trustees",
        "bodies": [
            "Employee Retirement System Board of Trustees",
            "Employees Retirement System Board of Trustees (inactive)",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider049",
        "name": "kancit_049",
        "agency": "Environmental Management Commission",
        "bodies": [
            "Environmental Management Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider050",
        "name": "kancit_050",
        "agency": "EPA Response Team",
        "bodies": [
            "EPA Response Team (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider051",
        "name": "kancit_051",
        "agency": "Equity Task Force",
        "bodies": [
            "Equity Task Force",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider052",
        "name": "kancit_052",
        "agency": "Ethics and Legal Review Committee",
        "bodies": [
            "Ethics and Legal Review Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider053",
        "name": "kancit_053",
        "agency": "F & G and T & I Joint Committee",
        "bodies": [
            "F & G and T & I Joint Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider054",
        "name": "kancit_054",
        "agency": "Fairness in Construction Board",
        "bodies": [
            "Fairness in Construction Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider055",
        "name": "kancit_055",
        "agency": "Fairness In Professional Goods & Services Board",
        "bodies": [
            "Fairness In Professional Goods & Services Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider056",
        "name": "kancit_056",
        "agency": "Finance & Administration Committee",
        "bodies": [
            "Finance & Administration Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider057",
        "name": "kancit_057",
        "agency": "Finance and Audit Committee",
        "bodies": [
            "Finance and Audit Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider058",
        "name": "kancit_058",
        "agency": "Finance and Governance Committee",
        "bodies": [
            "Finance and Governance Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider059",
        "name": "kancit_059",
        "agency": "Finance Governance &  Ethics  Work Session",
        "bodies": [
            "Finance Governance & Ethics Work Session",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider060",
        "name": "kancit_060",
        "agency": "Finance, Governance & Ethics Committee",
        "bodies": [
            "Finance, Governance & Ethics Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider061",
        "name": "kancit_061",
        "agency": "Finance, Governance & Neighborhoods Joint Committee",
        "bodies": [
            "Finance, Governance & Neighborhoods Joint Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider062",
        "name": "kancit_062",
        "agency": "Finance, Governance and Ethics Committee and Public Safety and Emergency Services Committee",  # noqa
        "bodies": [
            "Finance, Governance and Ethics Committee and Public Safety and Emergency Services Committee",  # noqa
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider063",
        "name": "kancit_063",
        "agency": "Finance, Governance and Public Safety Committee",
        "bodies": [
            "Finance, Governance and Public Safety Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider064",
        "name": "kancit_064",
        "agency": "Firefighters Pension System Board of Trustees",
        "bodies": [
            "Firefighters Pension System Board of Trustees",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider065",
        "name": "kancit_065",
        "agency": "Focused Deterrence Governing Board",
        "bodies": [
            "Focused Deterrence Governing Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider066",
        "name": "kancit_066",
        "agency": "Health Commission",
        "bodies": [
            "Health Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider067",
        "name": "kancit_067",
        "agency": "Health Foward Foundation - Community Advisory Committee",
        "bodies": [
            "Health Foward Foundation - Community Advisory Committee (inactive)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider068",
        "name": "kancit_068",
        "agency": "Healthcare System Board of Trustees",
        "bodies": [
            "Healthcare System Board of Trustees",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider069",
        "name": "kancit_069",
        "agency": "Historic Preservation Commission",
        "bodies": [
            "Historic Preservation Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider071",
        "name": "kancit_071",
        "agency": "Homesteading Authority",
        "bodies": [
            "Homesteading Authority (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider072",
        "name": "kancit_072",
        "agency": "Houseless Taskforce",
        "bodies": [
            "Houseless Taskforce",
            "HomelessTask Force (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider073",
        "name": "kancit_073",
        "agency": "Housing & Community Development Committee",
        "bodies": [
            "Housing & Community Development Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider074",
        "name": "kancit_074",
        "agency": "Housing and Planning, Zoning & Economic Development Committee",
        "bodies": [
            "Housing and Planning, Zoning & Economic Development Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider075",
        "name": "kancit_075",
        "agency": "Housing Authority",
        "bodies": [
            "Housing Authority",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider076",
        "name": "kancit_076",
        "agency": "Housing Committee",
        "bodies": [
            "Housing Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider077",
        "name": "kancit_077",
        "agency": "Housing Committee Worksession",
        "bodies": [
            "Housing Committee Worksession",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider078",
        "name": "kancit_078",
        "agency": "Housing Trust Fund Board",
        "bodies": [
            "Housing Trust Fund Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider079",
        "name": "kancit_079",
        "agency": "Human Relations",
        "bodies": [
            "Human Relations",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider080",
        "name": "kancit_080",
        "agency": "Human Rights Commission",
        "bodies": [
            "Human Rights Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider081",
        "name": "kancit_081",
        "agency": "Independence Avenue Special Design Review Districts",
        "bodies": [
            "Independence Avenue Special Design Review Districts",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider082",
        "name": "kancit_082",
        "agency": "International Committee",
        "bodies": [
            "International Committee (inactive)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider083",
        "name": "kancit_083",
        "agency": "International Energy Conservation Code",
        "bodies": [
            "International Energy Conservation Code",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider084",
        "name": "kancit_084",
        "agency": "Investment Committee",
        "bodies": [
            "Investment Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider085",
        "name": "kancit_085",
        "agency": "Jackson County Board of Equalization",
        "bodies": [
            "Jackson County Board of Equalization",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider086",
        "name": "kancit_086",
        "agency": "Jazz District Redevelopment Corp.",
        "bodies": [
            "Jazz District Redevelopment Corp.",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider087",
        "name": "kancit_087",
        "agency": "Joint Committee of Finance and Special Committee on Housing Policy",
        "bodies": [
            "Joint Committee of Finance and Special Committee on Housing Policy",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider088",
        "name": "kancit_088",
        "agency": "Kansas City Board of Election Commissioners",
        "bodies": [
            "Kansas City Board of Election Commissioners",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider089",
        "name": "kancit_089",
        "agency": "Kansas City Climate Protection Plan Steering Committee",
        "bodies": [
            "Kansas City Climate Protection Plan Steering Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider090",
        "name": "kancit_090",
        "agency": "Kansas City Climate Protection Steering Committee",
        "bodies": [
            "Kansas City Climate Protection Steering Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider091",
        "name": "kancit_091",
        "agency": "Kansas City Commission on Violent Crime",
        "bodies": [
            "Kansas City Commission on Violent Crime",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider092",
        "name": "kancit_092",
        "agency": "Kansas City COVID-19 Vaccine Task Force",
        "bodies": [
            "Kansas City COVID-19 Vaccine Task Force",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider093",
        "name": "kancit_093",
        "agency": "Kansas City Maintenance Reserve Corporation",
        "bodies": [
            "Kansas City Maintenance Reserve Corporation",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider094",
        "name": "kancit_094",
        "agency": "Kansas City Missouri Parking and Transportation Commission",
        "bodies": [
            "Kansas City Missouri Parking and Transportation Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider095",
        "name": "kancit_095",
        "agency": "Kansas City Museum Foundation Board",
        "bodies": [
            "Kansas City Museum Foundation Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider096",
        "name": "kancit_096",
        "agency": "Kansas City Redistricting Commission",
        "bodies": [
            "Kansas City Redistricting Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider097",
        "name": "kancit_097",
        "agency": "Kansas City Streetcar Authority",
        "bodies": [
            "Kansas City Streetcar Authority",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider098",
        "name": "kancit_098",
        "agency": "Kansas City Workers' Compensation Board",
        "bodies": [
            "Kansas City Workers' Compensation Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider099",
        "name": "kancit_099",
        "agency": "Kansas City Young Adult City Council",
        "bodies": [
            "Kansas City Young Adult City Council",
        ],
        "classification": CITY_COUNCIL,
    },
    {
        "class_name": "KancitSpider100",
        "name": "kancit_100",
        "agency": "Kansas City, Missouri Homesteading Authority",
        "bodies": [
            "Kansas City, Missouri Homesteading Authority",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider101",
        "name": "kancit_101",
        "agency": "KC Downtown Streetcar Transportation Development District",
        "bodies": [
            "KC Downtown Streetcar Transportation Development District (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider102",
        "name": "kancit_102",
        "agency": "KC Neighborhood Advisory Council",
        "bodies": [
            "KC Neighborhood Advisory Council",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider104",
        "name": "kancit_104",
        "agency": "KC STAT",
        "bodies": [
            "KC STAT (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider105",
        "name": "kancit_105",
        "agency": "KC Water Integrated Plan Advisory Committee",
        "bodies": [
            "KC Water Integrated Plan Advisory Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider106",
        "name": "kancit_106",
        "agency": "KC Youth Commission",
        "bodies": [
            "KC Youth Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider107",
        "name": "kancit_107",
        "agency": "KCATA",
        "bodies": [
            "KCATA",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider108",
        "name": "kancit_108",
        "agency": "KCATA Funding Review Committee",
        "bodies": [
            "KCATA Funding Review Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider109",
        "name": "kancit_109",
        "agency": "KCI Airport Community Improvement District Board",
        "bodies": [
            "KCI Airport Community Improvement District Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider110",
        "name": "kancit_110",
        "agency": "KCTGA Comprehensive HIV Prevention & Care Plan",
        "bodies": [
            "KCTGA Comprehensive HIV Prevention & Care Plan",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider111",
        "name": "kancit_111",
        "agency": "Land Bank Agency",
        "bodies": [
            "Land Bank Agency",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider112",
        "name": "kancit_112",
        "agency": "Land Bank Board of Commissioners",
        "bodies": [
            "Land Bank Board of Commissioners",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider113",
        "name": "kancit_113",
        "agency": "Landmarks Historic Trust Corporation",
        "bodies": [
            "Landmarks Historic Trust Corporation",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider114",
        "name": "kancit_114",
        "agency": "Legal Review Committee",
        "bodies": [
            "Legal Review Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider115",
        "name": "kancit_115",
        "agency": "Legislative Committee",
        "bodies": [
            "Legislative Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider116",
        "name": "kancit_116",
        "agency": "Legislative, Rules and Ethics Committee",
        "bodies": [
            "Legislative, Rules and Ethics Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider117",
        "name": "kancit_117",
        "agency": "LGBTQ Commission",
        "bodies": [
            "LGBTQ Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider118",
        "name": "kancit_118",
        "agency": "Lien Waiver Committee",
        "bodies": [
            "Lien Waiver Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider119",
        "name": "kancit_119",
        "agency": "Linwood Shopping Center CID Board of Director's Meeting",
        "bodies": [
            "Linwood Shopping Center CID Board of Director's Meeting",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider120",
        "name": "kancit_120",
        "agency": "Linwood Shopping Center Community Improvement District",
        "bodies": [
            "Linwood Shopping Center Community Improvement District",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider121",
        "name": "kancit_121",
        "agency": "Liquor Control Board of Review",
        "bodies": [
            "Liquor Control Board of Review",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider122",
        "name": "kancit_122",
        "agency": "Main Street Rail Transportation Development District",
        "bodies": [
            "Main Street Rail Transportation Development District",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider123",
        "name": "kancit_123",
        "agency": "Mayor's Commission for New Americans",
        "bodies": [
            "Mayor's Commission for New Americans",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider124",
        "name": "kancit_124",
        "agency": "Mayor's Commission on Reparations Committee",
        "bodies": [
            "Mayor's Commission on Reparations Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider125",
        "name": "kancit_125",
        "agency": "Mayor's New Tools Task Force Board",
        "bodies": [
            "Mayor's New Tools Task Force Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider126",
        "name": "kancit_126",
        "agency": "Metro North Crossing Community Improvement District",
        "bodies": [
            "Metro North Crossing Community Improvement District",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider127",
        "name": "kancit_127",
        "agency": "Midtown Housing Advisory Board",
        "bodies": [
            "Midtown Housing Advisory Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider128",
        "name": "kancit_128",
        "agency": "Municipal Art Commission",
        "bodies": [
            "Municipal Art Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider129",
        "name": "kancit_129",
        "agency": "Municipal Judicial Nominating Commission",
        "bodies": [
            "Municipal Judicial Nominating Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider130",
        "name": "kancit_130",
        "agency": "Municipal Officials and Officers Ethics Commission",
        "bodies": [
            "Municipal Officials and Officers Ethics Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider131",
        "name": "kancit_131",
        "agency": "Neighborhood and Housing Joint Committee",
        "bodies": [
            "Neighborhood and Housing Joint Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider132",
        "name": "kancit_132",
        "agency": "Neighborhood Development and Housing Committee",
        "bodies": [
            "Neighborhood Development and Housing Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider133",
        "name": "kancit_133",
        "agency": "Neighborhood Development Committee",
        "bodies": [
            "Neighborhood Development Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider134",
        "name": "kancit_134",
        "agency": "Neighborhood Planning and Development Committee",
        "bodies": [
            "Neighborhood Planning and Development Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider135",
        "name": "kancit_135",
        "agency": "Neighborhood Program Advisory Committee",
        "bodies": [
            "Neighborhood Program Advisory Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider137",
        "name": "kancit_137",
        "agency": "Neighborhood Tourist Development Fund (NTDF)",
        "bodies": [
            "Neighborhood Tourist Development Fund (NTDF)",
            "Neighborhood Tourist Development Fund (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider138",
        "name": "kancit_138",
        "agency": "Neighborhoods and Public Safety & Housing Joint Committee",
        "bodies": [
            "Neighborhoods and Public Safety & Housing Joint Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider139",
        "name": "kancit_139",
        "agency": "Neighborhoods and Public Safety Committee",
        "bodies": [
            "Neighborhoods and Public Safety Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider140",
        "name": "kancit_140",
        "agency": "Neighborhoods, Housing & Healthy Communities Committee",
        "bodies": [
            "Neighborhoods, Housing & Healthy Communities Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider141",
        "name": "kancit_141",
        "agency": "Northland Gateway Community Improvement District",
        "bodies": [
            "Northland Gateway Community Improvement District",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider142",
        "name": "kancit_142",
        "agency": "NPD and Special Committee on Housing Policy Committee",
        "bodies": [
            "NPD and Special Committee on Housing Policy Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider143",
        "name": "kancit_143",
        "agency": "Operations And Aviation",
        "bodies": [
            "Operations And Aviation",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider144",
        "name": "kancit_144",
        "agency": "Operations Committee",
        "bodies": [
            "Operations Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider145",
        "name": "kancit_145",
        "agency": "Parking and Transportation Commission",
        "bodies": [
            "Parking and Transportation Commission",
            "KC Parking and Transportation Commission (inactive)",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider146",
        "name": "kancit_146",
        "agency": "Parking Policy Review Board",
        "bodies": [
            "Parking Policy Review Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider148",
        "name": "kancit_148",
        "agency": "Parks and Recreation Board of Commissioners",
        "bodies": [
            "Parks and Recreation Board of Commissioners",
            "Parks & Recreation Board of Commissioners (inactive)",
        ],
        "classification": COMMISSION,
        "is_main": True,
        "agency_name": "Parks & Recreation Board of Commissioners - Kansas City",
    },
    {
        "class_name": "KancitSpider149",
        "name": "kancit_149",
        "agency": "Partners for Peace",
        "bodies": [
            "Partners for Peace",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider150",
        "name": "kancit_150",
        "agency": "Pension Reform Task Force Committee",
        "bodies": [
            "Pension Reform Task Force Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider151",
        "name": "kancit_151",
        "agency": "Planning and Zoning Committee",
        "bodies": [
            "Planning and Zoning Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider152",
        "name": "kancit_152",
        "agency": "Planning Zoning and Economic Development Committee and Neighborhoods and Public Safety Committee Joint Session",  # noqa
        "bodies": [
            "Planning Zoning and Economic Development Committee and Neighborhoods and Public Safety Committee Joint Session",  # noqa
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider153",
        "name": "kancit_153",
        "agency": "Planning, Zoning & Economic Development Committee",
        "bodies": [
            "Planning, Zoning & Economic Development Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider154",
        "name": "kancit_154",
        "agency": "Planning, Zoning and Economic Development -Finance, Governance and Ethics Committee",  # noqa
        "bodies": [
            "Planning, Zoning and Economic Development -Finance, Governance and Ethics Committee",  # noqa
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider155",
        "name": "kancit_155",
        "agency": "Port KC",
        "bodies": [
            "Port KC",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider156",
        "name": "kancit_156",
        "agency": "Property Maintenance Appeals Board",
        "bodies": [
            "Property Maintenance Appeals Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider157",
        "name": "kancit_157",
        "agency": "Public Budget Hearings",
        "bodies": [
            "Public Budget Hearings",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider158",
        "name": "kancit_158",
        "agency": "Public Hearing on Mast",
        "bodies": [
            "Public Hearing on Mast",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider159",
        "name": "kancit_159",
        "agency": "Public Hearing on Storm Sewer Construction Regulations and Material Specifications",  # noqa
        "bodies": [
            "Public Hearing on Storm Sewer Construction Regulations and Material Specifications",  # noqa
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider161",
        "name": "kancit_161",
        "agency": "Public Improvement Advisory Committee (PIAC)",
        "bodies": [
            "Public Improvement Advisory Committee (PIAC)",
            "Public Improvement Advisory Committee (inactive)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider162",
        "name": "kancit_162",
        "agency": "Public Safety & Emergency Services Committee",
        "bodies": [
            "Public Safety & Emergency Services Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider163",
        "name": "kancit_163",
        "agency": "Public Safety and Neighborhoods Committee",
        "bodies": [
            "Public Safety and Neighborhoods Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider164",
        "name": "kancit_164",
        "agency": "Public Safety Group",
        "bodies": [
            "Public Safety Group",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider165",
        "name": "kancit_165",
        "agency": "PZE and Transportation Joint Comittee",
        "bodies": [
            "PZE and Transportation Joint Comittee",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider166",
        "name": "kancit_166",
        "agency": "PZE Committee Worksession",
        "bodies": [
            "PZE Committee Worksession",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider167",
        "name": "kancit_167",
        "agency": "Redistricting Advisory Board",
        "bodies": [
            "Redistricting Advisory Board (inactive)",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider168",
        "name": "kancit_168",
        "agency": "Risk Management Committee",
        "bodies": [
            "Risk Management Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider169",
        "name": "kancit_169",
        "agency": "Rules And Audit Committee",
        "bodies": [
            "Rules And Audit Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider170",
        "name": "kancit_170",
        "agency": "Sav KC",
        "bodies": [
            "Sav KC",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider171",
        "name": "kancit_171",
        "agency": "Senior Citizens' Advisory Council",
        "bodies": [
            "Senior Citizens' Advisory Council",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider172",
        "name": "kancit_172",
        "agency": "Service First Meetings",
        "bodies": [
            "Service First Meetings (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider173",
        "name": "kancit_173",
        "agency": "Small Business Task Force (SMBTF)",
        "bodies": [
            "Small Business Task Force (SMBTF)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider174",
        "name": "kancit_174",
        "agency": "Small Business, Entrepreneurship & Jobs Committee",
        "bodies": [
            "Small Business, Entrepreneurship & Jobs Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider175",
        "name": "kancit_175",
        "agency": "Special Committee for Emergency Services",
        "bodies": [
            "Special Committee for Emergency Services",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider176",
        "name": "kancit_176",
        "agency": "Special Committee for Legal Review",
        "bodies": [
            "Special Committee for Legal Review",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider177",
        "name": "kancit_177",
        "agency": "Special Committee for Municipal Rehabilitation and Detention",
        "bodies": [
            "Special Committee for Municipal Rehabilitation and Detention",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider178",
        "name": "kancit_178",
        "agency": "Special Committee on Housing Policy",
        "bodies": [
            "Special Committee on Housing Policy",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider179",
        "name": "kancit_179",
        "agency": "Special Committee on Small Businesses",
        "bodies": [
            "Special Committee on Small Businesses",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider180",
        "name": "kancit_180",
        "agency": "Special Redistricting Committee",
        "bodies": [
            "Special Redistricting Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider181",
        "name": "kancit_181",
        "agency": "Strategic Planning Session",
        "bodies": [
            "Strategic Planning Session",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider182",
        "name": "kancit_182",
        "agency": "Tax Increment Financing Commission",
        "bodies": [
            "Tax Increment Financing Commission (inactive)",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider183",
        "name": "kancit_183",
        "agency": "Tenant's Right to Counsel",
        "bodies": [
            "Tenant's Right to Counsel",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider184",
        "name": "kancit_184",
        "agency": "The Antioch Center Community Improvement District",
        "bodies": [
            "The Antioch Center Community Improvement District (inactive)",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider185",
        "name": "kancit_185",
        "agency": "Transportation & Infrastructure Committee",
        "bodies": [
            "Transportation & Infrastructure Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider186",
        "name": "kancit_186",
        "agency": "Transportation and Infrastructure & Planning, Zoning and Development Joint Committee",  # noqa
        "bodies": [
            "Transportation and Infrastructure & Planning, Zoning and Development Joint Committee",  # noqa
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider187",
        "name": "kancit_187",
        "agency": "Transportation and Infrastructure Committee",
        "bodies": [
            "Transportation and Infrastructure Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider188",
        "name": "kancit_188",
        "agency": "Transportation and Infrastructure Committee Worksession",
        "bodies": [
            "Transportation and Infrastructure Committee Worksession",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider189",
        "name": "kancit_189",
        "agency": "Transportation and Infrastructure Worksession",
        "bodies": [
            "Transportation and Infrastructure Worksession",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider190",
        "name": "kancit_190",
        "agency": "Transportation, Infrastructure and Operations Committee",
        "bodies": [
            "Transportation, Infrastructure and Operations Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider191",
        "name": "kancit_191",
        "agency": "Vine Street Community Improvement District",
        "bodies": [
            "Vine Street Community Improvement District",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider192",
        "name": "kancit_192",
        "agency": "Violence Free KC Committee",
        "bodies": [
            "Violence Free KC Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider193",
        "name": "kancit_193",
        "agency": "Violence Free KC Committee (VFKCC)",
        "bodies": [
            "Violence Free KC Committee (VFKCC)",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider194",
        "name": "kancit_194",
        "agency": "Vision Zero Task Force",
        "bodies": [
            "Vision Zero Task Force",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider195",
        "name": "kancit_195",
        "agency": "VisitKC",
        "bodies": [
            "VisitKC",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider196",
        "name": "kancit_196",
        "agency": "Water Utilities Advisory Board",
        "bodies": [
            "Water Utilities Advisory Board",
        ],
        "classification": BOARD,
    },
    {
        "class_name": "KancitSpider197",
        "name": "kancit_197",
        "agency": "Westport Events Management Committee",
        "bodies": [
            "Westport Events Management Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider198",
        "name": "kancit_198",
        "agency": "Worksession of the Finance & Audit Committee",
        "bodies": [
            "Worksession of the Finance & Audit Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider199",
        "name": "kancit_199",
        "agency": "Youth Development Committee",
        "bodies": [
            "Youth Development Committee",
        ],
        "classification": COMMITTEE,
    },
    {
        "class_name": "KancitSpider200",
        "name": "kancit_200",
        "agency": "Multi-Modal Transportation Commission",
        "bodies": [
            "Multi-Modal Transportation Commission",
        ],
        "classification": COMMISSION,
    },
    {
        "class_name": "KancitSpider201",
        "name": "kancit_201",
        "agency": "Linwood Square Shopping Center",
        "bodies": [
            "Linwood Square Shopping Center",
        ],
        "classification": NOT_CLASSIFIED,
    },
    {
        "class_name": "KancitSpider202",
        "name": "kancit_202",
        "agency": "Joint Committee of the Council Standing Committees",
        "bodies": [
            "Joint Committee of the Council Standing Committees",
        ],
        "classification": COMMITTEE,
    },
]


def create_spiders():
    """
    Dynamically create spider classes using the spider_configs list
    and register them in the global namespace.
    """
    for config in spider_configs:
        class_name = config["class_name"]

        if class_name not in globals():
            # Build attributes dict without class_name
            attrs = {k: v for k, v in config.items() if k != "class_name"}

            # Dynamically create the spider class
            spider_class = type(
                class_name,
                (KancitMissouricityMixin,),
                attrs,
            )

            # Register the class in the global namespace
            globals()[class_name] = spider_class


# Create all spider classes at module load
create_spiders()
