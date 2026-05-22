# Business Email & Report Manager

A complete AI-powered business communication and reporting assistant built 
with Python and the OpenAI API.

## What It Does

| Feature | Description |
|---|---|
| Email Writer | Writes professional emails with optional live web research |
| Report Generator | Analyzes data and generates structured business reports |
| Meeting Summarizer | Converts raw meeting notes into clean summaries with action items |
| Data Analyzer | Answers business questions about numerical data with insights |
| Client Communication | Drafts proposals, updates, and follow-ups with live research |

## Tools

| Tool | Purpose |
|---|---|
| Calculator | Handles financial calculations and percentages |
| Web Search | Searches the web live using DuckDuckGo — no API key needed |
| Data Analyzer | Calculates business metrics from lists and dictionaries |
| Report Formatter | Generates professional report structures |

## Installation

1. Clone the repository:
git clone https://github.com/yourusername/business-assistant.git
cd business-assistant

2. Create and activate a virtual environment:
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

3. Install dependencies:
pip install -r requirements.txt

4. Set up your API key:
cp .env.example .env
   Then open `.env` and replace the placeholder with your real OpenAI API key.

## Configuration

You only need one API key:
- **OpenAI API key** — get it from https://platform.openai.com

Web search uses DuckDuckGo which requires no API key.

## Usage
python business_assistant.py

Then choose from the interactive menu.

## Example Interactions

**Email Writer:**
Purpose: announce Q2 sales results
Recipient: stakeholders
Tone: formal
Research: tech market trends 2026

**Report Generator:**
Report type: sales
Period: Q1 2026
Data: {"Jan": 50000, "Feb": 65000, "Mar": 70000}

**Meeting Summarizer:**
Date: May 22 2026
Attendees: Sarah, Ahmed, John
Notes: [paste notes] → type END when done

**Data Analyzer:**
Query: What is the average monthly revenue and growth rate?
Data: [50000, 55000, 60000, 65000, 70000, 75000]

**Client Communication:**
Type: project proposal
Client: ABC Technologies
Context: Website redesign, 3 month timeline, budget $50k
Tone: professional

## Project Structure
business-assistant/
├── business_assistant.py   # Main program and all 5 features
├── tools.py                # Tool functions and schemas
├── requirements.txt        # Project dependencies
├── .env.example            # API key template
├── .env                    # Your actual API keys (never pushed to GitHub)
└── examples/
├── email_examples.txt
├── report_examples.txt
└── meeting_examples.txt

## Dependencies

- `openai` — OpenAI API client
- `python-dotenv` — loads environment variables from .env file
- `ddgs` — DuckDuckGo search, no API key required

## Built With

- Python 3.x
- OpenAI API (gpt-4o-mini)
- ddgs