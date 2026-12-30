import uuid
from datetime import datetime

import streamlit as st
from langchain_core.messages import HumanMessage

st.set_page_config(
    page_title="Waypoint | AI Trip Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

try:
    from main import app
except Exception as exc:
    st.error("The travel-planning graph could not be initialized.")
    st.caption(f"{type(exc).__name__}: {exc}")
    st.stop()


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --ink: #172a3a;
        --muted: #647789;
        --teal: #087e83;
        --line: #e4eceb;
        --paper: #f7faf9;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 87% 2%, rgba(139, 218, 196, .22), transparent 34%),
            var(--paper);
        color: var(--ink);
        font-family: 'DM Sans', sans-serif;
    }

    header[data-testid="stHeader"] {
        background: rgba(247, 250, 249, .94);
    }

    section[data-testid="stSidebar"],
    [data-testid="collapsedControl"] {
        display: none !important;
    }

    .block-container {
        max-width: 1120px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3, [data-testid="stMetricValue"] {
        font-family: 'Manrope', sans-serif;
        color: var(--ink);
    }

    [data-testid="stWidgetLabel"] p,
    [data-testid="stCaption"],
    [data-testid="stMarkdownContainer"] p {
        color: var(--muted);
    }

    [data-testid="stTextArea"] textarea {
        min-height: 180px;
        border: 1px solid #d7e5e2 !important;
        border-radius: 14px !important;
        background: #ffffff !important;
        color: var(--ink) !important;
        caret-color: var(--teal);
    }

    [data-testid="stTextArea"] textarea::placeholder {
        color: #7a8b98 !important;
        opacity: 1;
    }

    [data-testid="stTextArea"] textarea:focus {
        border-color: var(--teal) !important;
        box-shadow: 0 0 0 3px rgba(8, 126, 131, .12) !important;
    }

    .hero-copy {
        min-height: 340px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding: 2.3rem;
        border: 1px solid rgba(255,255,255,.85);
        border-radius: 24px;
        background: linear-gradient(140deg, #e4f4ef 0%, #edf5f7 65%, #f5f4ec 100%);
        box-shadow: 0 16px 42px rgba(34, 73, 82, .07);
        margin: .4rem 0 1.5rem;
    }

    .hero-photo {
        position: relative;
        height: 340px;
        overflow: hidden;
        border-radius: 24px;
        background: #d7e8e3;
        box-shadow: 0 16px 42px rgba(34, 73, 82, .12);
        margin: .4rem 0 1.5rem;
    }

    .hero-photo img {
        width: 100%;
        height: 100%;
        display: block;
        object-fit: cover;
    }

    .hero-photo::after {
        position: absolute;
        inset: 45% 0 0;
        content: "";
        background: linear-gradient(transparent, rgba(10, 28, 38, .7));
    }

    .hero-photo-label {
        position: absolute;
        z-index: 1;
        bottom: 1.2rem;
        left: 1.3rem;
        color: #fff;
        font-size: .9rem;
        font-weight: 600;
        text-shadow: 0 1px 8px rgba(0,0,0,.4);
    }

    .eyebrow {
        color: var(--teal);
        font-size: .73rem;
        font-weight: 700;
        letter-spacing: .15em;
    }

    .hero-copy h1 {
        font-size: clamp(2.2rem, 5vw, 3.8rem);
        line-height: 1.08;
        margin: .45rem 0 .7rem;
        letter-spacing: -.055em;
    }

    .hero-copy p {
        color: #536b78;
        font-size: 1.05rem;
        max-width: 520px;
        margin: 0;
    }

    .feature-pill {
        display: inline-block;
        margin: 1.15rem .4rem 0 0;
        padding: .42rem .76rem;
        border: 1px solid rgba(8,126,131,.13);
        border-radius: 999px;
        background: rgba(255,255,255,.68);
        color: #35636a;
        font-size: .8rem;
        font-weight: 600;
    }

    .section-heading {
        margin: 1.5rem 0 .45rem;
        font-family: 'Manrope', sans-serif;
        font-size: 1.35rem;
        font-weight: 700;
        letter-spacing: -.025em;
    }

    .helper {
        color: var(--muted);
        font-size: .92rem;
        margin-bottom: 1rem;
    }

    .small-note {
        color: var(--muted);
        font-size: .82rem;
    }

    .inspiration-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 1rem;
        margin: 1.5rem 0 2rem;
    }

    .inspiration-card {
        position: relative;
        min-height: 175px;
        overflow: hidden;
        border-radius: 18px;
        background: #d7e8e3;
        box-shadow: 0 8px 24px rgba(34, 73, 82, .1);
    }

    .inspiration-card img {
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        transition: transform .35s ease;
    }

    .inspiration-card:hover img {
        transform: scale(1.05);
    }

    .inspiration-card::after {
        position: absolute;
        inset: 30% 0 0;
        content: "";
        background: linear-gradient(transparent, rgba(10, 28, 38, .78));
    }

    .inspiration-card span {
        position: absolute;
        z-index: 1;
        right: 1rem;
        bottom: 1rem;
        left: 1rem;
        color: #fff;
        font-size: 1rem;
        font-weight: 700;
    }

    @media (max-width: 760px) {
        .hero-copy {
            min-height: 280px;
            padding: 1.6rem;
        }

        .hero-photo {
            height: 250px;
        }

        .inspiration-grid {
            grid-template-columns: 1fr;
        }
    }

    div.stButton > button[kind="primary"],
    div.stFormSubmitButton > button[kind="primary"] {
        border: 0;
        border-radius: 12px;
        background: linear-gradient(100deg, #087e83, #16a18e);
        color: white;
        font-weight: 700;
        min-height: 2.8rem;
        box-shadow: 0 7px 18px rgba(8,126,131,.18);
    }

    div.stButton > button[kind="primary"]:hover,
    div.stFormSubmitButton > button[kind="primary"]:hover {
        border: 0;
        background: linear-gradient(100deg, #066c70, #108c7b);
        color: white;
    }

    div.stButton > button:not([kind="primary"]) {
        border: 1px solid #d5e5e1 !important;
        border-radius: 12px !important;
        background: #ffffff !important;
        color: var(--ink) !important;
        font-weight: 600;
    }

    div.stButton > button:not([kind="primary"]):hover {
        border-color: #9dc9bf !important;
        background: #edf7f4 !important;
        color: var(--teal) !important;
    }

    div.stButton > button p {
        color: inherit !important;
    }

    div[data-testid="stDownloadButton"] > button {
        border-radius: 12px;
        border: 1px solid #b9d8d1;
        color: #086c70;
        font-weight: 700;
    }

    [data-testid="stMetric"] {
        padding: .8rem 1rem;
        border: 1px solid var(--line);
        border-radius: 14px;
        background: rgba(255,255,255,.78);
    }

    [data-testid="stTabs"] button {
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def make_download(plan: dict[str, str]) -> str:
    return f"""# Your Waypoint trip plan

**Created:** {plan["created_at"]}

## Your prompt

{plan["request"]}

## Complete plan

{plan["final_response"]}

## Flight options

{plan["flights"] or "No flight details were returned."}

## Hotel and sightseeing research

{plan["hotels"] or "No hotel research was returned."}

## Weather

{plan["weather"] or "No weather information was returned."}

## Draft itinerary

{plan["itinerary"] or "No separate itinerary was returned."}

---
Please verify schedules, availability, prices, and booking terms with providers before booking.
"""


hero_copy, hero_image = st.columns([1.05, 0.95], gap="large")
with hero_copy:
    st.markdown(
        """
        <div class="hero-copy">
            <span class="eyebrow">WAYPOINT · YOUR PERSONAL TRIP STUDIO</span>
            <h1>Plan a trip<br>to remember.</h1>
            <p>Tell your travel agents what you have in mind. They will research
            flights, stays, and local weather before shaping your ideas into a
            day-by-day trip.</p>
            <div>
                <span class="feature-pill">Flight research</span>
                <span class="feature-pill">Stay recommendations</span>
                <span class="feature-pill">Weather insights</span>
                <span class="feature-pill">Downloadable plan</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with hero_image:
    st.markdown(
        """
        <div class="hero-photo">
            <img
                src="https://images.unsplash.com/photo-1599661046827-dacff0c0f09a?auto=format&amp;fit=crop&amp;w=1400&amp;q=85"
                alt="Historic Indian fort beside a lake"
            >
            <span class="hero-photo-label">A little inspiration for the road ahead</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    '<div class="section-heading">1. Describe your trip</div>'
    '<div class="helper">Include your starting city, destination, dates or trip '
    'length, budget, and what you want the agents to plan.</div>',
    unsafe_allow_html=True,
)

st.session_state.setdefault("trip_prompt", "")
example_prompts = [
    (
        "Mysore · 4 days",
        "Plan a complete 4-day trip to Mysore from Shivamogga for 2 people "
        "under ₹25,000. Include flight options or practical alternatives, "
        "hotels, sightseeing, local transport, and a day-by-day itinerary.",
    ),
    (
        "Coorg · family",
        "Plan a 3-day family trip from Bengaluru to Coorg for 2 adults and "
        "2 children. Recommend comfortable stays, nature activities, local "
        "food, transport, and an estimated total budget.",
    ),
    (
        "Kerala · 5 days",
        "Plan a 5-day trip from Hyderabad to Kerala for 2 travelers. Include "
        "transport options, places to stay, sightseeing, local food, and a "
        "day-by-day budget-conscious itinerary.",
    ),
]

sample_columns = st.columns(len(example_prompts))
for column, (label, sample) in zip(sample_columns, example_prompts):
    with column:
        if st.button(label, use_container_width=True):
            st.session_state["trip_prompt"] = sample
            st.rerun()

with st.form("trip_prompt_form"):
    prompt = st.text_area(
        "Your travel prompt",
        key="trip_prompt",
        height=180,
        placeholder=(
            "For example: Plan a 4-day trip from Shivamogga to Mysore for "
            "2 people under ₹25,000. Include transport, hotels, sightseeing, "
            "and a day-by-day itinerary."
        ),
        help="The agents use this prompt directly. They will not run until you submit it.",
        label_visibility="collapsed",
    )
    submitted = st.form_submit_button(
        "Create my trip plan",
        type="primary",
        use_container_width=True,
    )

st.caption(
    "Your prompt is sent directly to the agents. Be as specific as you like; "
    "you can edit a sample or write your own."
)

if not st.session_state.get("trip_plan"):
    st.markdown(
        '<div class="section-heading">A few places to spark an idea</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="inspiration-grid">
            <div class="inspiration-card">
                <img
                    src="https://images.unsplash.com/photo-1599661046827-dacff0c0f09a?auto=format&amp;fit=crop&amp;w=700&amp;q=80"
                    alt="Historic Indian fort"
                >
                <span>Chase a little history</span>
            </div>
            <div class="inspiration-card">
                <img
                    src="https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&amp;fit=crop&amp;w=700&amp;q=80"
                    alt="Open road winding through red rock hills"
                >
                <span>Take the scenic route</span>
            </div>
            <div class="inspiration-card">
                <img
                    src="https://images.unsplash.com/photo-1524492412937-b28074a5d7da?auto=format&amp;fit=crop&amp;w=700&amp;q=80"
                    alt="The Taj Mahal reflected in its garden pool"
                >
                <span>Find a view worth the journey</span>
            </div>
        </div>
        <p class="small-note">Travel inspiration photos from
        <a href="https://unsplash.com" target="_blank" rel="noreferrer">Unsplash</a>.</p>
        """,
        unsafe_allow_html=True,
    )


if submitted:
    if not prompt.strip():
        st.error("Write a trip prompt first. The agents need your request to get started.")
    else:
        st.session_state.pop("trip_plan", None)
        request = prompt.strip()
        thread_id = st.session_state.setdefault(
            "trip_thread_id", f"streamlit-{uuid.uuid4().hex}"
        )
        config = {"configurable": {"thread_id": thread_id}}
        input_state = {
            "messages": [HumanMessage(content=request)],
            "user_query": request,
            "flight_results": "",
            "hotel_results": "",
            "weather_results": "",
            "itinerary": "",
            "llm_calls": 0,
        }

        stage_names = {
            "flight_agent": "Researching flight options",
            "hotel_agent": "Finding stays and sights",
            "weather_agent": "Checking local weather and forecast",
            "itinerary_agent": "Building your day-by-day itinerary",
        }
        latest_state: dict[str, object] = {}
        current_stage = "Starting the travel agents"
        progress = st.progress(0.0, text=current_stage)
        status = st.status("Your travel agents are getting started", expanded=True)

        try:
            completed = 0
            for event in app.stream(
                input_state,
                config=config,
                stream_mode="updates",
            ):
                for node_name, update in event.items():
                    if node_name not in stage_names:
                        continue
                    current_stage = stage_names[node_name]
                    if isinstance(update, dict):
                        latest_state.update(update)
                    completed += 1
                    progress.progress(
                        min(completed / len(stage_names), 1.0),
                        text=current_stage,
                    )
                    status.write(f"Completed: {current_stage.lower()}.")
                    status.update(label=current_stage, state="running", expanded=True)

            final_messages = latest_state.get("messages", [])
            final_message = final_messages[-1] if final_messages else None
            final_response = getattr(final_message, "content", "")
            if not isinstance(final_response, str) or not final_response.strip():
                raise RuntimeError("The final agent did not return a travel plan.")

            st.session_state["trip_plan"] = {
                "request": request,
                "final_response": final_response,
                "flights": str(latest_state.get("flight_results", "")),
                "hotels": str(latest_state.get("hotel_results", "")),
                "weather": str(latest_state.get("weather_results", "")),
                "itinerary": str(latest_state.get("itinerary", "")),
                "created_at": datetime.now().astimezone().strftime(
                    "%B %d, %Y at %I:%M %p %Z"
                ),
            }
            progress.progress(1.0, text="Your plan is ready")
            status.update(
                label="Your trip plan is ready",
                state="complete",
                expanded=False,
            )
        except Exception as exc:
            progress.empty()
            status.update(
                label=f"Trip planning stopped: {current_stage}",
                state="error",
                expanded=True,
            )
            st.error(f"Could not complete the trip plan ({type(exc).__name__}).")
            with st.expander("Technical details"):
                st.code(str(exc))


plan = st.session_state.get("trip_plan")
if plan:
    st.markdown(
        '<div class="section-heading">2. Your trip plan</div>',
        unsafe_allow_html=True,
    )
    metric_columns = st.columns(3)
    metric_columns[0].metric("Research areas", "Flights · stays · weather")
    metric_columns[1].metric("Agent steps", "4")
    metric_columns[2].metric(
        "Created", plan["created_at"].split(" at ", 1)[0]
    )

    file_name = f"travel-plan-{datetime.now():%Y%m%d-%H%M}.md"
    st.download_button(
        "Download complete plan",
        data=make_download(plan),
        file_name=file_name,
        mime="text/markdown",
        type="primary",
        use_container_width=True,
    )

    overview_tab, flights_tab, stays_tab, weather_tab, itinerary_tab = st.tabs(
        ["Complete plan", "Flights", "Hotels & sights", "Weather", "Day-by-day"]
    )
    with overview_tab:
        st.markdown(plan["final_response"])
    with flights_tab:
        st.info(
            "Flight guidance is based on airport and airline reference data; it "
            "does not confirm live routes, fares, or availability."
        )
        if plan["flights"]:
            st.markdown(plan["flights"])
        else:
            st.warning("The flight research agent returned no listings.")
    with stays_tab:
        if plan["hotels"]:
            st.markdown(plan["hotels"])
        else:
            st.warning("The hotel research agent returned no recommendations.")
    with weather_tab:
        st.caption("Weather data is provided by OpenWeather and may change.")
        if plan["weather"]:
            st.text(plan["weather"])
        else:
            st.warning("The weather research agent returned no information.")
    with itinerary_tab:
        if plan["itinerary"]:
            st.markdown(plan["itinerary"])
        else:
            st.warning("The itinerary agent returned no separate draft.")
else:
    st.markdown(
        '<div class="section-heading">2. Your plan will appear here</div>'
        '<div class="helper">Submit a prompt above to run the travel agents. '
        'Nothing is generated automatically.</div>',
        unsafe_allow_html=True,
    )
