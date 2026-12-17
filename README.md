# Farm2Kitchen

## Project Description
Farm2Kitchen is a web-based application developed to connect farmers directly with customers, enabling fresh farm produce to reach kitchens without intermediaries. The project focuses on providing a simple, user-friendly platform where users can explore products, place orders, and manage basic interactions efficiently.

This application is built using **Django** as the backend framework, with **HTML, CSS, and JavaScript** used for creating a responsive and interactive frontend. The system demonstrates full-stack web development concepts including routing, templates, static files, and database integration.

---

## Technologies Used
- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite (default Django database)
- **Tools:** VS Code, Git, GitHub

---

## Features
- User-friendly interface for browsing farm products  
- Dynamic pages rendered using Django templates  
- Responsive design using CSS  
- Backend logic handled with Django views and models  
- Secure and scalable project structure  

---

## Project Objective
The main objective of Farm2Kitchen is to eliminate middlemen between farmers and consumers, ensuring fair pricing for farmers and fresh produce for customers while also serving as a practical implementation of full-stack web development using Django.

---

## How to Run the Project
1. Clone the repository:
   ```bash
   git clone https://github.com/AdeshTikande/Farm2kitchen_.git
   ```
2. Install dependencies and run the local development server:
   ```bash
   cd Farm2kitchen_
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   export DEBUG=True
   python manage.py migrate
   python manage.py runserver
   ```

## Render demo deployment

The `render.yaml` Blueprint config builds a free demo service. It generates a
production `SECRET_KEY`, disables Django debug mode, and serves static assets
with WhiteNoise. The deployment intentionally removes the checked-in SQLite
database and runs migrations against a fresh database. Render's free filesystem
is temporary, so accounts and orders may reset after a restart or redeploy; do
not use this demo for real transactions.

To deploy, create a new Blueprint in Render and select this repository. For
persistent customer and order data, use a managed database and a paid plan
instead of this demo configuration.
