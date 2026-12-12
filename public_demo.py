
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# --------------------------------------------------
# PUBLIC DEMO CONFIGURATION
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "data" / "public_demo.db"

st.set_page_config(
    page_title="Sifuna Mashinani | Public Demo",
    page_icon="vote_icon.svg",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DEMO_NOTICE = (
    "PUBLIC DEMO â€” fictional sample operational data; "
    "please don't enter real personal information."
)


# --------------------------------------------------

# LMM CLASSIC MOVEMENT AND ELECTION MONITORING THEME
st.markdown("""
<style>

/* Main dashboard */
.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Formal LMM identity banner */
.hero-banner {
    background: #082b68;
    color: white;
    padding: 26px 30px;
    border-radius: 3px;
    border-left: 7px solid #087bb5;
    border-bottom: 3px solid #00a6c7;
    margin-bottom: 22px;
    box-shadow: none;
}

.hero-banner h1 {
    color: white !important;
    font-size: clamp(25px, 3vw, 36px);
    font-weight: 700;
    margin: 0 0 10px 0;
}

.hero-banner p {
    color: #edf5ff !important;
    font-size: 15px;
    margin: 0 0 5px 0;
}

/* Classic monitoring metric cards */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #cbd8e6;
    border-top: 3px solid #0b4d91;
    border-radius: 3px;
    padding: 14px 16px;
    box-shadow: none;
}

[data-testid="stMetricLabel"] {
    color: #46566a;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #082b68;
    font-weight: 700;
}

/* Section headings */
.main h2, .main h3 {
    color: #082b68;
    font-weight: 700;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #cbd8e6;
}

/* Sidebar institutional styling */
[data-testid="stSidebar"] {
    background: #082b68;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #ffffff;
}

[data-testid="stSidebar"] hr {
    border-color: #42628c;
}

/* Mobile-only adjustments: desktop remains unchanged */
@media (max-width: 640px) {
    .main .block-container {
        padding-top: 0.8rem;
        padding-left: 0.8rem;
        padding-right: 0.8rem;
    }

    .hero-banner {
        padding: 20px 17px;
        margin-bottom: 16px;
    }

    .hero-banner h1 {
        font-size: 25px;
    }

    .hero-banner p {
        font-size: 14px;
    }

    [data-testid="stMetric"] {
        padding: 10px;
    }
}
</style>
""", unsafe_allow_html=True)


# LMM CONSISTENT DASHBOARD BUTTONS
st.markdown("""
<style>
/* Consistent button shape, height and typography */
.stButton > button,
[data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-secondary"] {
    min-height: 42px;
    padding: 8px 18px;
    border-radius: 5px;
    font-size: 14px;
    font-weight: 600;
    transition: background 0.15s ease, border-color 0.15s ease;
}

/* Primary LMM blue buttons */
.stButton > button[kind="primary"],
[data-testid="stBaseButton-primary"] {
    background: #0b4d91;
    color: white;
    border: 1px solid #0b4d91;
}

/* Secondary buttons */
.stButton > button[kind="secondary"],
[data-testid="stBaseButton-secondary"] {
    background: white;
    color: #0b4d91;
    border: 1px solid #0b4d91;
}

/* Hover */
.stButton > button:hover {
    background: #087bb5;
    color: white;
    border-color: #00a6c7;
}

/* Consistent keyboard focus */
.stButton > button:focus-visible {
    outline: 2px solid #00c2e0;
    outline-offset: 2px;
}
</style>
""", unsafe_allow_html=True)

# DATABASE: READ-ONLY CONNECTION
# --------------------------------------------------

@st.cache_resource
def get_database_uri():
    return DB_PATH.resolve().as_uri() + "?mode=ro"


def read_query(query, params=()):
    try:
        with sqlite3.connect(get_database_uri(), uri=True) as con:
            return pd.read_sql_query(query, con, params=params)
    except Exception as exc:
        st.error(f"Unable to read demo data: {exc}")
        return pd.DataFrame()


def get_count(query, params=()):
    result = read_query(query, params)
    if result.empty:
        return 0
    return int(result.iloc[0, 0])


# --------------------------------------------------
# GENERAL HELPERS
# --------------------------------------------------

def show_empty_message(df, message="No sample records available."):
    if df.empty:
        st.info(message)
        return True
    return False


def format_number(value):
    return f"{int(value):,}"


def show_demo_header():
    st.warning(DEMO_NOTICE, icon="âš ï¸")
    st.caption(
        "This is a demonstration environment. "
        "All operational records and election results are fictional. "
        "Public IEBC geography is used for demonstration."
    )


# --------------------------------------------------

# LMM MOBILE SIDEBAR COMPACTNESS
st.markdown("""
<style>
@media (max-width: 640px) {
    [data-testid="stSidebar"] {
        min-width: 220px;
    }
    [data-testid="stSidebar"] [data-testid="stAlert"] {
        display: none;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding-top: 0.1rem;
        padding-bottom: 0.1rem;
        margin-bottom: 0.1rem;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        margin-bottom: 0.25rem;
    }
    [data-testid="stSidebar"] hr {
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
    }
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR NAVIGATION: CLEAN CLASSIC MENU
st.markdown("""
<style>
/* Sidebar spacing */
[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding-top: 1rem;
}

/* Large, inviting navigation buttons */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background: #123c75;
    border: 1px solid #42628c;
    border-radius: 6px;
    padding: 13px 15px;
    margin-bottom: 7px;
    min-height: 48px;
    transition: background 0.15s ease, border-color 0.15s ease;
}

/* Hover effect */
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #0757a5;
    border-color: #00c2e0;
}

/* Highlight selected page */
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #087bb5;
    border: 2px solid #00c2e0;
    box-shadow: inset 4px 0 0 #ffffff;
}

/* Clear, larger button text */
[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: white !important;
    font-size: 15px;
    font-weight: 600;
    margin: 0;
}

/* Keep sidebar content scrollable only when needed */
[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    overflow-y: auto;
}

/* Phone: slightly tighter spacing, still easy to tap */
@media (max-width: 640px) {
    [data-testid="stSidebar"] [role="radiogroup"] label {
        padding: 11px 13px;
        min-height: 44px;
        margin-bottom: 5px;
    }
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("LMM DASHBOARD")

page = st.sidebar.radio(
    " ",
    [
        "Overview",
        "Geography",
        "Leadership",
        "Polling Stations",
        "Events & Attendance",
        "Field Reports",
        "Issues & Follow-ups",
        "Elections & Results",
        "Excel Downloads",
    ],
    label_visibility="collapsed",
)


# LMM UNIFORM SIDEBAR BUTTONS
st.markdown("""
<style>
[data-testid="stSidebar"] [role="radiogroup"] {
    width: 100%;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    display: flex;
    align-items: center;
    width: 100%;
    box-sizing: border-box;
    min-height: 43px;
    padding: 9px 12px;
    margin: 0 0 6px 0;
    border-radius: 5px;
    border: 1px solid #42628c;
    background: #123c75;
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    font-size: 14px;
    font-weight: 600;
    line-height: 1.25;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #0757a5;
    border-color: #00c2e0;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #087bb5;
    border: 2px solid #00c2e0;
    box-shadow: inset 3px 0 0 white;
}

@media (max-width: 640px) {
    [data-testid="stSidebar"] [role="radiogroup"] label {
        min-height: 42px;
        padding: 8px 11px;
        margin-bottom: 5px;
    }
}
</style>
""", unsafe_allow_html=True)


# LMM SIDEBAR UNIFORM WIDTH FIX
st.markdown("""
<style>
/* Make the navigation list fill the sidebar */
[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    width: 100% !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 6px !important;
}

/* Force every navigation label to identical dimensions */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    width: 100% !important;
    max-width: 100% !important;
    min-width: 100% !important;
    min-height: 43px !important;
    box-sizing: border-box !important;
    display: flex !important;
    align-items: center !important;
    padding: 9px 13px !important;
    margin: 0 !important;
    border-radius: 5px !important;
    flex: 0 0 auto !important;
}

/* Keep label text from controlling button width */
[data-testid="stSidebar"] [data-testid="stRadio"] label > div {
    flex: 1 1 auto !important;
    width: 100% !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    width: 100% !important;
    margin: 0 !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    line-height: 1.25 !important;
}

/* Active page */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: #087bb5 !important;
    border: 2px solid #00c2e0 !important;
    box-shadow: inset 3px 0 0 white !important;
}

/* Phone adjustments only */
@media (max-width: 640px) {
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        min-height: 42px !important;
    }
}
</style>
""", unsafe_allow_html=True)

# PAGE: OVERVIEW
# --------------------------------------------------

if page == "Overview":
    st.markdown("""
    <section class="hero-banner">
        <h1>Linda Mwananchi Movement</h1>
        <p><strong>Sifuna Mashinani Dashboard</strong></p>
        <p>County coordination, field activities and polling station coverage</p>
    </section>
    """, unsafe_allow_html=True)

    st.subheader("National Geography")

    counties = get_count("SELECT COUNT(*) FROM counties")
    constituencies = get_count("SELECT COUNT(*) FROM constituencies")
    wards = get_count("SELECT COUNT(*) FROM wards")
    stations = get_count("SELECT COUNT(*) FROM polling_stations")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Counties", format_number(counties))
    c2.metric("Constituencies", format_number(constituencies))
    c3.metric("Wards", format_number(wards))
    c4.metric("Polling Stations", format_number(stations))
    st.subheader("Polling Stations by County")

    county_data = read_query("""
        SELECT
            c.name AS County,
            (SELECT COUNT(*) FROM polling_stations p
             WHERE p.county_id = c.id) AS Polling_Stations
        FROM counties c
        ORDER BY c.name
    """)

    fig = px.bar(
        county_data,
        x="County",
        y="Polling_Stations",
        title="Polling Stations by County",
    )

    fig.update_layout(
        autosize=True,
        height=400,
        xaxis_tickangle=-60,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"staticPlot": True, "responsive": True, "displayModeBar": False},
        theme=None,
    )

    st.divider()
    st.caption(
        "PUBLIC DEMO | Fictional sample operational data. "
        "Public IEBC geography. Please do not enter real personal information."
    )


# PAGE: GEOGRAPHY
# --------------------------------------------------

elif page == "Geography":
    st.title("Geographical Structure")

    counties = read_query("""
        SELECT id, name
        FROM counties
        ORDER BY name
    """)

    if show_empty_message(counties):
        st.stop()

    selected_county = st.selectbox(
        "Select County",
        counties["name"].tolist(),
    )

    county_id = int(
        counties.loc[
            counties["name"] == selected_county, "id"
        ].iloc[0]
    )

    summary = read_query("""
        SELECT
            (SELECT COUNT(*) FROM constituencies
             WHERE county_id = ?) AS Constituencies,
            (SELECT COUNT(*) FROM wards
             WHERE county_id = ?) AS Wards,
            (SELECT COUNT(*) FROM polling_stations
             WHERE county_id = ?) AS Polling_Stations
    """, (county_id, county_id, county_id))

    a, b, c = st.columns(3)
    a.metric("Constituencies", int(summary.iloc[0]["Constituencies"]))
    b.metric("Wards", int(summary.iloc[0]["Wards"]))
    c.metric("Polling Stations", int(summary.iloc[0]["Polling_Stations"]))

    constituency_data = read_query("""
        SELECT id, name
        FROM constituencies
        WHERE county_id = ?
        ORDER BY name
    """, (county_id,))

    st.subheader("Constituencies")

    if not show_empty_message(constituency_data):
        st.dataframe(
            constituency_data[["name"]].rename(
                columns={"name": "Constituency"}
            ),
            use_container_width=True,
            hide_index=True,
        )

    selected_constituency = st.selectbox(
        "Explore a Constituency",
        constituency_data["name"].tolist(),
    )

    constituency_id = int(
        constituency_data.loc[
            constituency_data["name"] == selected_constituency,
            "id"
        ].iloc[0]
    )

    wards_data = read_query("""
        SELECT id, name
        FROM wards
        WHERE constituency_id = ?
        ORDER BY name
    """, (constituency_id,))

    st.subheader("Wards")

    if not show_empty_message(wards_data):
        st.dataframe(
            wards_data[["name"]].rename(
                columns={"name": "Ward"}
            ),
            use_container_width=True,
            hide_index=True,
        )

    selected_ward = st.selectbox(
        "Explore a Ward",
        wards_data["name"].tolist(),
    )

    ward_id = int(
        wards_data.loc[
            wards_data["name"] == selected_ward, "id"
        ].iloc[0]
    )

    station_data = read_query("""
        SELECT
            source_key AS Station_Code,
            name AS Polling_Station
        FROM polling_stations
        WHERE ward_id = ?
        ORDER BY name
    """, (ward_id,))

    st.subheader("Polling Stations in Selected Ward")
    st.metric("Stations", len(station_data))

    if not show_empty_message(station_data):
        st.dataframe(
            station_data,
            use_container_width=True,
            hide_index=True,
        )


# --------------------------------------------------
# PAGE: LEADERSHIP
# --------------------------------------------------

elif page == "Leadership":
    st.title("Leadership Structure")
    st.write("Fictional representatives for demonstration purposes.")

    counties = read_query("""
        SELECT id, name FROM counties ORDER BY name
    """)

    selected_county = st.selectbox(
        "Filter by County",
        ["All Counties"] + counties["name"].tolist(),
    )

    query = """
        SELECT
            r.name AS Representative,
            r.level AS Level,
            c.name AS County,
            co.name AS Constituency,
            w.name AS Ward,
            p.name AS Polling_Station,
            r.status AS Status
        FROM representatives r
        LEFT JOIN counties c ON c.id = r.county_id
        LEFT JOIN constituencies co ON co.id = r.constituency_id
        LEFT JOIN wards w ON w.id = r.ward_id
        LEFT JOIN polling_stations p ON p.id = r.polling_station_id
    """

    if selected_county != "All Counties":
        query += " WHERE c.name = ?"
        data = read_query(
            query + " ORDER BY c.name, r.level",
            (selected_county,),
        )
    else:
        data = read_query(query + " ORDER BY c.name, r.level")

    if not show_empty_message(data):
        st.metric("Sample Representatives", len(data))
        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True,
        )


# --------------------------------------------------
# PAGE: POLLING STATIONS
# --------------------------------------------------

elif page == "Polling Stations":
    st.title("Polling Station Register")

    counties = read_query("""
        SELECT id, name FROM counties ORDER BY name
    """)

    selected_county = st.selectbox(
        "County",
        counties["name"].tolist(),
    )

    county_id = int(
        counties.loc[
            counties["name"] == selected_county, "id"
        ].iloc[0]
    )

    constituencies = read_query("""
        SELECT id, name FROM constituencies
        WHERE county_id = ?
        ORDER BY name
    """, (county_id,))

    selected_constituency = st.selectbox(
        "Constituency",
        ["All Constituencies"] + constituencies["name"].tolist(),
    )

    query = """
        SELECT
            p.source_key AS Station_Code,
            p.name AS Polling_Station,
            w.name AS Ward,
            co.name AS Constituency,
            c.name AS County
        FROM polling_stations p
        LEFT JOIN counties c ON c.id = p.county_id
        LEFT JOIN constituencies co ON co.id = p.constituency_id
        LEFT JOIN wards w ON w.id = p.ward_id
        WHERE p.county_id = ?
    """

    params = [county_id]

    if selected_constituency != "All Constituencies":
        query += " AND co.name = ?"
        params.append(selected_constituency)

    query += " ORDER BY co.name, w.name, p.name"

    stations_data = read_query(query, tuple(params))

    search = st.text_input(
        "Search station name or code",
        placeholder="Enter a station name or code",
    )

    if search:
        mask = (
            stations_data["Polling_Station"].str.contains(
                search, case=False, na=False
            )
            | stations_data["Station_Code"].str.contains(
                search, case=False, na=False
            )
        )
        stations_data = stations_data[mask]

    st.metric("Matching Polling Stations", len(stations_data))

    if not show_empty_message(stations_data):
        st.dataframe(
            stations_data,
            use_container_width=True,
            hide_index=True,
        )


# --------------------------------------------------
# PAGE: EVENTS AND ATTENDANCE
# --------------------------------------------------

elif page == "Events & Attendance":
    st.title("Events & Attendance")

    events_data = read_query("""
        SELECT
            e.name AS Event,
            e.category AS Category,
            e.planned_date AS Planned_Date,
            e.actual_date AS Actual_Date,
            c.name AS County,
            co.name AS Constituency,
            w.name AS Ward,
            e.venue AS Venue,
            e.expected_attendance AS Expected_Attendance,
            e.actual_attendance AS Actual_Attendance,
            e.status AS Status
        FROM events e
        LEFT JOIN counties c ON c.id = e.county_id
        LEFT JOIN constituencies co ON co.id = e.constituency_id
        LEFT JOIN wards w ON w.id = e.ward_id
        ORDER BY e.planned_date DESC
    """)

    if not show_empty_message(events_data):
        st.metric("Sample Events", len(events_data))
        st.dataframe(
            events_data,
            use_container_width=True,
            hide_index=True,
        )

        attendance = read_query("""
            SELECT
                e.name AS Event,
                COUNT(a.id) AS Attendance_Records
            FROM events e
            LEFT JOIN event_attendance a ON a.event_id = e.id
            GROUP BY e.id, e.name
            ORDER BY e.name
        """)

        st.subheader("Attendance Records by Event")
        st.bar_chart(
            attendance.set_index("Event")
        )


# --------------------------------------------------
# PAGE: FIELD REPORTS
# --------------------------------------------------

elif page == "Field Reports":
    st.title("Field Activity Reports")

    reports = read_query("""
        SELECT
            ar.report_date AS Report_Date,
            ar.activity AS Activity,
            c.name AS County,
            co.name AS Constituency,
            w.name AS Ward,
            ar.people_reached AS People_Reached,
            ar.achievements AS Achievements,
            ar.challenges AS Challenges,
            ar.recommendations AS Recommendations,
            ar.next_steps AS Next_Steps
        FROM activity_reports ar
        LEFT JOIN counties c ON c.id = ar.county_id
        LEFT JOIN constituencies co ON co.id = ar.constituency_id
        LEFT JOIN wards w ON w.id = ar.ward_id
        ORDER BY ar.report_date DESC
    """)

    if not show_empty_message(reports):
        st.metric(
            "Sample Reports",
            len(reports),
        )

        st.dataframe(
            reports,
            use_container_width=True,
            hide_index=True,
        )

        reached = pd.to_numeric(
            reports["People_Reached"],
            errors="coerce"
        ).fillna(0).sum()

        st.metric(
            "Total Fictional People Reached",
            format_number(reached),
        )


# --------------------------------------------------
# PAGE: ISSUES AND FOLLOW-UPS
# --------------------------------------------------

elif page == "Issues & Follow-ups":
    st.title("Issues & Follow-ups")

    issues_data = read_query("""
        SELECT
            i.description AS Issue,
            c.name AS County,
            co.name AS Constituency,
            w.name AS Ward,
            i.priority AS Priority,
            i.status AS Status,
            i.required_action AS Required_Action,
            i.deadline AS Deadline,
            i.resolution_notes AS Resolution
        FROM issues i
        LEFT JOIN counties c ON c.id = i.county_id
        LEFT JOIN constituencies co ON co.id = i.constituency_id
        LEFT JOIN wards w ON w.id = i.ward_id
        ORDER BY i.created_at DESC
    """)

    if not show_empty_message(issues_data):
        st.metric("Sample Issues", len(issues_data))

        st.dataframe(
            issues_data,
            use_container_width=True,
            hide_index=True,
        )



# --------------------------------------------------
# PAGE: ELECTIONS AND RESULTS
# --------------------------------------------------

elif page == "Elections & Results":
    st.title("Elections & Results")

    st.error(
        "IMPORTANT: Every election and result shown here is fictional. "
        "These figures are not official election results."
    )

    elections = read_query("""
        SELECT
            id,
            year,
            election_type,
            election_date,
            position,
            scope,
            status,
            county_id
        FROM elections
        ORDER BY year DESC
    """)

    if show_empty_message(elections):
        st.stop()

    county_names = read_query("""
        SELECT id, name FROM counties
    """)

    elections = elections.merge(
        county_names,
        left_on="county_id",
        right_on="id",
        how="left",
        suffixes=("", "_county"),
    )

    selected_election = st.selectbox(
        "Select Demonstration Election",
        elections["name"].tolist(),
    )

    election = elections[
        elections["name"] == selected_election
    ].iloc[0]

    st.warning(election["status"])

    results = read_query("""
        SELECT
            p.name AS Polling_Station,
            p.source_key AS Station_Code,
            sr.registered_voters AS Registered_Voters,
            sr.turnout AS Turnout,
            sr.valid_votes AS Valid_Votes,
            sr.rejected_votes AS Rejected_Votes,
            ca.name AS Candidate,
            cr.votes AS Votes
        FROM polling_station_results sr
        JOIN polling_stations p
            ON p.id = sr.polling_station_id
        JOIN candidate_results cr
            ON cr.station_result_id = sr.id
        JOIN candidates ca
            ON ca.id = cr.candidate_id
        WHERE sr.election_id = ?
        ORDER BY p.name, ca.name
    """, (int(election["id"]),))

    if not show_empty_message(results):
        st.dataframe(
            results,
            use_container_width=True,
            hide_index=True,
        )

        candidate_totals = (
            results.groupby("Candidate")["Votes"]
            .sum()
            .reset_index()
        )

        st.subheader("Fictional Candidate Vote Totals")

        fig = px.bar(
            candidate_totals,
            x="Candidate",
            y="Votes",
            title="Illustrative Sample Votes Only",
        )
        st.plotly_chart(fig, use_container_width=True, config={"responsive": True, "staticPlot": True, "displayModeBar": False}, theme=None)


# --------------------------------------------------
# PAGE: EXCEL DOWNLOADS
# --------------------------------------------------

elif page == "Excel Downloads":
    st.title("Excel Reporting Templates")

    st.info(
        "Downloadable reporting templates will be added in the next "
        "development step. They will use public polling-station geography "
        "and blank reporting fields, without real representative contacts."
    )

    st.subheader("Planned workbook contents")

    st.markdown("""
    1. **Polling Station Register** â€” county, constituency, ward,
       station code and station name.
    2. **Field Activities** â€” visits, activities, achievements and
       follow-up actions.
    3. **Issues & Follow-ups** â€” issues, priority, action and status.
    4. **Instructions** â€” how to complete and return the workbook.

    The private dashboard's authenticated downloads will later restrict
    each representative to their assigned geographical area.
    """)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.caption("Sifuna Mashinani Dashboard")
st.sidebar.caption("Public Demo â€¢ Read-only")
st.sidebar.caption("Fictional operational records")


# LMM MOBILE SIDEBAR DRAWER FIX
st.markdown("""
<style>
@media (max-width: 640px) {
    [data-testid="stSidebar"] {
        width: min(78vw, 280px) !important;
        min-width: min(78vw, 280px) !important;
        max-width: 280px !important;
    }

    [data-testid="stSidebarCollapseButton"],
    [data-testid="stExpandSidebarButton"] {
        width: 38px !important;
        height: 38px !important;
        min-width: 38px !important;
        border-radius: 7px !important;
    }

    [data-testid="stSidebarCollapseButton"] svg,
    [data-testid="stExpandSidebarButton"] svg {
        display: none !important;
    }

    [data-testid="stSidebarCollapseButton"]::after,
    [data-testid="stExpandSidebarButton"]::after {
        content: "☰";
        font-size: 22px;
        line-height: 1;
        color: #082b68;
    }
}
</style>
""", unsafe_allow_html=True)



