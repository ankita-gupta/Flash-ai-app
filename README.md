# Flask AI App

This is a Flask-based web application designed to handle customer inquiries using an AI assistant. The application provides a simple interface for users to interact with the AI model and receive helpful and concise responses.

## Features

- **Homepage**: A user-friendly interface served at the root endpoint (`/`).
- **AI Response Generation**: A `/generate` endpoint that processes user messages and returns AI-generated responses.
- **Modular Design**: The application is structured with separate modules for better maintainability.

## Endpoints
- **GET /**: Renders the homepage.
- **POST /generate**: Accepts a JSON payload with a message field and returns an AI-generated response.

