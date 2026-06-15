# FlashFeed — Campus Feedback System
    A web-based platform that empowers students to share campus feedback in real time, and allows administrators to respond, moderate, and resolve issues efficiently.


## Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the App](#running-the-app)
- [Default Admin Credentials](#default-admin-credentials)
- [Usage](#usage)
- [Database Schema](#database-schema)
- [Contributing](#contributing)

---

## About the Project

**FlashFeed** is a campus feedback web application built with **Flask** using the **Factory Pattern** and **MVC architecture**. Students can post anonymous or named feedback across different campus categories (e.g., Wi-Fi, Cafeteria, Lecture Halls), upvote issues they care about, and report inappropriate content. Administrators can monitor reports, respond to posts, and manage the platform from a dedicated dashboard.

---

## Features

### Student / User Features
- **Register & Login** — Create an account with email & password authentication
- **Post Feedback** — Submit feedback up to 200 characters, organized by category
- **Upvote Posts** — Upvote/un-upvote posts to surface the most important issues
- **Search** — Search all posts by keyword
- **Report Content** — Flag inappropriate posts with a reason (Spam, Harassment, etc.)
- **Profile Page** — View your own posts and posts you've upvoted
- **Browse by Category** — Filter the feed by: Lecture Halls, Cafeteria, Sports, Wi-Fi, Transportation, Facilities, Other

### Admin Features
- **Admin Dashboard** — Overview of total posts, users, and open reports
- **Respond to Posts** — Post official admin responses (up to 500 characters) to any feedback
- **Moderate Content** — Remove, restore, or permanently delete posts
- **Manage Reports** — View open reports, dismiss them or remove the offending post
- **Mark as Resolved** — Update post status to `resolved` when an issue has been addressed
- **User Management** — View all registered users

---

## Tech Stack

| Layer        | Technology                   |
|--------------|------------------------------|
| Backend      | Python 3, Flask 3.0.0        |
| Database     | SQLite (via `sqlite3`)       |
| Auth         | Werkzeug password hashing, Flask sessions |
| Templating   | Jinja2 (HTML templates)      |
| Frontend     | HTML5, CSS3, JavaScript      |
| Architecture | MVC + Application Factory Pattern |

---

## Project Structure

```
FlashFeed/
├── app.py                  # Application entry point
├── app_factory.py          # Flask app factory (blueprints, error handlers)
├── config.py               # App configuration (categories, roles, limits)
├── requirements.txt        # Python dependencies
├── flashfeed.db            # SQLite database (auto-created on first run)
│
├── models/                 # Data layer — raw DB queries
│   ├── database.py         # DB connection + schema initialization
│   ├── user_model.py       # User CRUD operations
│   ├── post_model.py       # Post CRUD, upvote, search
│   ├── report_model.py     # Report management
│   └── response_model.py   # Admin response management
│
├── controllers/            # Business logic layer
│   ├── auth_controller.py  # Registration, login, session management
│   ├── post_controller.py  # Feed, post creation, upvoting, search
│   ├── admin_controller.py # Admin dashboard, moderation, stats
│   ├── report_controller.py
│   └── search_controller.py
│
├── routes/                 # URL routing (Flask Blueprints)
│   ├── auth_routes.py      # /register, /login, /logout
│   ├── feed_routes.py      # / (main feed)
│   ├── post_routes.py      # /post/new, /post/upvote
│   ├── report_routes.py    # /report
│   ├── search_routes.py    # /search
│   ├── profile_routes.py   # /profile
│   └── admin_routes.py     # /admin/*
│
├── templates/              # Jinja2 HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── profile.html
│   ├── search.html
│   ├── post_form.html
│   ├── report_form.html
│   ├── admin/
│   └── errors/             # 404, 500, 403 error pages
│
└── static/                 # CSS, JS, and static assets
```

---

## Getting Started

### Prerequisites

- Python 3.8 or higher
- `pip` (Python package manager)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kareem-ihab/FlashFeed.git
   cd FlashFeed
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate

   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

```bash
python app.py
```

Then open your browser and go to: **http://localhost:5000**

The database (`flashfeed.db`) and a default admin account are created automatically on the first run.

---

## Default Admin Credentials

| Field    | Value      |
|----------|------------|
| Username | `admin`    |
| Password | `admin123` |

 **Change the default admin password** after your first login in a production environment.

---

## Usage

### As a Student
1. Go to `http://localhost:5000`
2. **Register** a new account or browse the feed as a guest
3. **Log in** to post feedback, upvote issues, or report content
4. Use the **category filter** or **search bar** to find specific issues
5. Visit your **profile** to see your post history

### As an Admin
1. Log in with admin credentials
2. Navigate to the **Admin Dashboard** (`/admin`)
3. View site statistics — open reports, total posts, total users
4. Click on any post to **respond**, **resolve**, or **remove** it
5. Go to **Reports** to review flagged content and take action

---

## Database Schema

| Table       | Description                                      |
|-------------|--------------------------------------------------|
| `users`     | Stores user accounts (username, email, role)     |
| `posts`     | Student feedback posts with category and status  |
| `upvotes`   | Tracks which user upvoted which post (unique)    |
| `reports`   | Content reports with reason and status           |
| `responses` | Admin responses linked to specific posts         |

**Post statuses:** `active` · `resolved` · `removed`  
**Report statuses:** `open` · `dismissed` · `resolved`  
**User roles:** `user` · `admin`

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

---

Built as a Software Engineering course project — Year 2, Semester 1.
