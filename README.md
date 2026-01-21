# Campus Lost and Found Portal

## Project Overview
The **Campus Lost and Found Portal** is a web-based application designed to solve a common real-world problem on university campuses: lost personal items. This platform provides a centralized, digital hub where students can report lost items and browse found items, streamlining the process of reclaiming misplaced property.

Built with **Python (Flask)** and **MySQL**, the application features a modern, visually stunning "Glassmorphism" user interface that prioritizes user experience and accessibility.

## Team Members

| Name | Student ID |
|------|------------|
| **Muskan Rampal** | 253269 |
| **Amanpreet** | 253461 |

## Project Context
This project was developed as a final capstone to demonstrate the application of advanced programming skills. It embodies creativity and innovation by replacing outdated physical lost-and-found boxes with a secure, accessible digital solution that positively impacts the campus community.

## Feature Highlights
- **Report Lost Items**: Secure form with image upload capabilities.
- **Browse Found Items**: A responsive grid layout displaying recently found items.
- **Claim System**: Detailed claim form requiring proof of ownership.
- **User Authentication**: Secure Login/Signup system to prevent spam and verify reporters.
- **Glassmorphism UI**: A premium, modern design aesthetic using semi-transparent elements and background blurs.

## Contributions
In accordance with the project guidelines, both team members contributed equally to the design and implementation of the software solution, tackling a complex scope appropriate for a group effort.

### Muskan Rampal (253269)
*   **Backend Architecture**: Designed the core Flask application structure and routing logic.
*   **Database Management**: Implemented the **MySQL** database schema using **SQLAlchemy**, creating models for `Users`, `Items`, and `Claims`.
*   **Authentication System**: Developed the secure login and signup functionality using `Flask-Login`, including password hashing and session management.
*   **Business Logic**: Wrote the server-side logic for handling secure file uploads (UUID renaming) and processing claim requests.

### Amanpreet (253461)
*   **Frontend Design System**: Created the global "Stunning" design language (`main.css`), implementing the **Glassmorphism** aesthetic, color palettes, and typography (Outfit & Space Grotesk).
*   **User Interface Implementation**: Developed the responsive Jinja2 templates (`base.html`, `home.html`, `item_detail.html`) to ensure the app looks professional across all devices.
*   **User Experience (UX)**: Implemented CSS animations (`fade-in`, hover effects) and JavaScript interactions to make the application feel dynamic and alive.
*   **Visual consistency**: Ensured the navigation bar and layout containers were perfectly aligned and consistent throughout the user journey.

### Joint Efforts
*   **System Design**: Collaboratively planned the functionality and user flow of the application.
*   **Database Integration**: Worked together to ensure the frontend forms correctly interfaced with the backend database models.
*   **Testing & Debugging**: Jointly verified the application's stability, fixed image upload bugs, and refined the UI based on iterative testing.

## Tech Stack
*   **Backend**: Python, Flask, SQLAlchemy, Flask-Login
*   **Database**: MySQL (via PyMySQL)
*   **Frontend**: HTML5, CSS3 (Custom Glassmorphism), JavaScript
*   **Tools**: Git, VS Code

## How to Run
1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Configure Environment**:
    Update `.env` with your MySQL credentials.
3.  **Run Application**:
    ```bash
    python app.py
    ```
    The application will automatically create the database and tables on the first run.
