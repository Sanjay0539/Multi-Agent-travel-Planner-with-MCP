# Waypoint — Multi-Agent Travel Planner with MCP

Waypoint is a LangGraph travel planner using MCP servers: Aviationstack for
flight reference data, Tavily for hotel research, and OpenWeather for weather.
A Groq model drafts the itinerary. Run it from the command line or Streamlit.

## What it does

- Accepts a free-form travel request, such as a destination, trip length, budget,
  interests, and traveler count.
- Uses Aviationstack MCP airport and airline reference data to inform flight
  recommendations.
- Searches for hotel and destination information through Tavily MCP.
- Retrieves current conditions and a short forecast through OpenWeather MCP.
- Uses a Groq-hosted language model to draft a day-by-day itinerary and final
  travel plan.
- Saves LangGraph checkpoints to PostgreSQL by thread ID.
- Shows agent progress and separates results into Complete plan, Flights,
  Hotels & sights, Weather, and Day-by-day tabs in the Streamlit interface.
- Lets the user download the complete result, including weather details, as a
  Markdown file.

The Streamlit page also provides sample prompts and travel-inspiration photos.
The sample prompts only fill the prompt box; the agents run after the user
submits a prompt.

## How the agents work

The graph in `main.py` runs these nodes sequentially:

```text
START
  -> flight_agent
  -> hotel_agent
  -> weather_agent
  -> itinerary_agent
  -> END
```

1. **`flight_agent`** retrieves airport and airline reference data from the
   Aviationstack MCP server and asks Groq for flight guidance.
2. **`hotel_agent`** searches Tavily MCP for hotel and destination information.
3. **`weather_agent`** extracts the destination and retrieves current weather
   and forecast data from the OpenWeather MCP server.
4. **`itinerary_agent`** asks Groq to draft the travel plan using the request
   and the collected flight, hotel, and weather information.

The graph state contains the original request, message history, research
results, itinerary, and LLM call count. `PostgresSaver` persists graph
checkpoints in PostgreSQL so each run can be associated with a thread ID. The
command-line runner uses a fixed thread ID; the Streamlit app creates one for
the browser session.

## Project layout

```text
.
├── main.py                 # LangGraph state, agents, graph, and CLI runner
├── mcp_client.py           # Tavily, Aviationstack, and weather MCP clients
├── weather_mcp_server.py   # OpenWeather MCP server
├── frontend.py             # Streamlit trip-planning interface
├── requirements.txt        # Main application dependencies
└── aviationstack-mcp/      # Aviationstack MCP server package
```

## Requirements

- Python 3.10 or newer for the application; Python 3.13 or newer for the
  Aviationstack MCP package
- PostgreSQL server
- API keys for Groq, Aviationstack, Tavily, and OpenWeather
- Internet access for the APIs, Google Fonts, and Unsplash images

The API providers may apply rate limits or charge for usage according to your
account and plan.

## Installation

When cloning the repository, include the Aviationstack MCP submodule:

```powershell
git clone --recurse-submodules https://github.com/Sanjay0539/Multi-Agent-travel-Planner-with-MCP.git
```

If you already cloned without submodules, initialize it with:

```powershell
git submodule update --init --recursive
```

Open PowerShell in the project directory and create the application
environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install application dependencies

Install the declared application dependencies:

```powershell
python -m pip install -r requirements.txt
```

The Aviationstack MCP package has its own Python 3.13+ environment:

```powershell
py -3.13 -m venv .\aviationstack-mcp\.venv
.\aviationstack-mcp\.venv\Scripts\python.exe -m pip install -e .\aviationstack-mcp
```

Create a PostgreSQL database for the checkpointer. For example, from `psql`:

```sql
CREATE DATABASE langgraph_memory;
```

`PostgresSaver.setup()` creates and updates the checkpointer tables in that
database when the application starts. The PostgreSQL server must be running and
the configured database must already exist.

## Configuration

Create a `.env` file in the project root. Add your own provider keys and
PostgreSQL connection string; do not commit this file or share its contents.

```dotenv
GROQ_API_KEY=your_groq_api_key
AVIATIONSTACK_API_KEY=your_aviationstack_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
DATABASE_URL=postgresql://postgres:your_url_encoded_password@localhost:5432/langgraph_memory
```

The application loads these values with `python-dotenv`. The PostgreSQL URI
must use URL-encoded credentials if they contain reserved characters. For
example, encode `@` in a password as `%40`. Keep a single literal `@` as the
separator between credentials and the database host.

The Groq model ID is configured in `main.py`. It must be available to the
Groq account associated with `GROQ_API_KEY`; change it there if the model
becomes unavailable.

## Run the application

### Streamlit interface

With the virtual environment active, run:

```powershell
streamlit run frontend.py
```

Enter a prompt in the main page or select a sample prompt, edit it if needed,
and click **Create my trip plan**. The agents do not run automatically. When
planning completes, review the Complete plan, Flights, Hotels & sights,
Weather, and Day-by-day tabs. Use **Download complete plan** to save a Markdown
copy that includes the weather results.

### Command-line interface

Run:

```powershell
python main.py
```

Enter a travel request when prompted. The command-line runner invokes the same
LangGraph workflow as the Streamlit interface.

## Data sources and limitations

- **Flights:** The flight agent uses Aviationstack airport and airline
  reference data to produce model-generated guidance; it does not fetch or
  verify live fares or a specific route. Confirm schedules, fares, and
  availability with an airline or booking provider.
- **Hotels and sightseeing:** Tavily returns web search results. They are
  research leads, not confirmed reservations, endorsements, or guaranteed
  current prices.
- **Weather:** OpenWeather provides current conditions and a short forecast.
  Conditions can change; confirm them with a current local forecast before
  travel.
- **Budget and itinerary:** The budget and trip details are sent to the language
  model as prompt instructions. The application does not calculate or enforce
  a live booking budget.
- **Images:** The Streamlit page uses remote Unsplash images as travel
  inspiration; they are illustrative and are not recommendations for the
  generated itinerary.

Always confirm prices, schedules, operating hours, accommodation availability,
and booking terms with the relevant providers before making travel decisions.

## Credential safety

Keep `.env` and all API keys private. Do not upload `.env`, virtual environment
folders, or Python cache files to a public repository. If a key or database
password has been exposed, rotate it with its provider.
