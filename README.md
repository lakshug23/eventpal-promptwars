# EventPal - Physical Event Experience Assistant

EventPal is an AI-powered web application designed to help users plan, manage, and optimize **Physical Event Experiences**. Whether you're organizing a small corporate gathering, a massive music festival, a beautiful wedding, or a tech conference, EventPal leverages Google's cutting-edge Gemini AI to provide actionable, structured advice.

## The Physical Event Experience Vertical
Planning and executing physical events involves complex logistics, scheduling, attendee management, and spatial design. EventPal addresses this vertical by providing:
1. **Venue Setup & Layout Suggestions**: Best practices for traffic flow, seating, and spatial organization.
2. **Scheduling / Timeline Optimization**: Structuring the event flow to maximize engagement and minimize dead time.
3. **Essential Checklists**: Comprehensive lists covering A/V tech, catering, permits, and staff.
4. **Pro Tips for Attendee Experience**: Enhancements that make an event memorable (e.g., lighting, interactive zones, accessibility).

## Tech Stack
- **Backend**: Python Flask
- **Frontend**: Vanilla HTML5, CSS3, JavaScript
- **AI Integration**: Google GenAI SDK (`gemini-1.5-flash`)
- **Deployment**: Docker, Gunicorn (Ready for Google Cloud Run)

## How It Works
1. **User Input**: The user describes their event (e.g., "I'm planning a 200-person outdoor wedding in July").
2. **Contextual AI Processing**: The Flask backend constructs a prompt that injects the EventPal system persona and passes the user request along with chat history to the Gemini API.
3. **Structured Response**: Gemini returns a formatted markdown response containing specific categories (Layout, Schedule, Checklist, Tips).
4. **Interactive UI**: The frontend receives the response, parses the markdown, and displays it in a modern, responsive chat interface.

## Running Locally

### Prerequisites
- Python 3.8+
- [Optional] Docker

### Setup
1. Clone this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your Google Gemini API key (optional, as one is provided in `app.py` for demonstration):
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
4. Run the Flask application:
   ```bash
   python app.py
   ```
5. Open your browser to `http://localhost:8080`

## Deployment to Google Cloud Run

This application is fully containerized and ready for Google Cloud Run.

1. Build the Docker image:
   ```bash
   docker build -t eventpal .
   ```
2. Run locally via Docker to test:
   ```bash
   docker run -p 8080:8080 -e PORT=8080 eventpal
   ```
3. Deploy using Google Cloud CLI:
   ```bash
   gcloud run deploy eventpal --source . --port 8080 --allow-unauthenticated
   ```

## Design Choices
- **Glassmorphism UI**: Uses a sleek dark mode with subtle blurs and gradients for a premium feel.
- **Responsive Chat**: Works seamlessly on desktop and mobile devices.
- **Streaming UI Elements**: Includes a typing indicator and smooth auto-scrolling for better UX.