# Full-Stack Todo Web Application

A comprehensive todo application built with Next.js for the frontend and FastAPI for the backend, featuring real-time synchronization, user authentication, and responsive design.

## Features

- User authentication and authorization
- Create, read, update, and delete todo items
- Task categorization and tagging
- Priority levels and due dates
- Real-time synchronization
- Responsive design for all devices
- Dark/light mode support

## Tech Stack

- **Frontend**: Next.js 14+, TypeScript, Tailwind CSS
- **Backend**: FastAPI, Python 3.9+
- **Database**: SQLite (with migration path to PostgreSQL)
- **Authentication**: JWT tokens with refresh mechanism
- **Deployment**: Docker, Docker Compose

## Getting Started

### Prerequisites

- Node.js 18+ for frontend
- Python 3.9+ for backend
- Docker (optional, for containerized deployment)

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env.local` file with the following content:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
   NEXT_PUBLIC_BASE_URL=http://localhost:3000
   ```

4. Start the development server:
   ```bash
   npm run dev
   ```

5. Visit `http://localhost:3000` in your browser.

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file with the following content:
   ```
   DATABASE_URL=sqlite:///./todo_app.db
   SECRET_KEY=your-super-secret-key-change-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

6. Start the development server:
   ```bash
   uvicorn main:app --reload
   ```

7. Visit `http://localhost:8000/docs` for API documentation.

### Docker Setup

1. Build and start the services:
   ```bash
   docker-compose up --build
   ```

2. The frontend will be available at `http://localhost:3000`
3. The backend API will be available at `http://localhost:8000`
4. The API documentation will be available at `http://localhost:8000/docs`

## Kubernetes Deployment

The application can also be deployed to a Kubernetes cluster using Minikube and Helm.

### Prerequisites

- Docker Desktop (running)
- kubectl
- minikube
- helm

### Deployment Steps

1. Ensure Docker Desktop is running
2. Start Minikube:
   ```bash
   minikube start --driver=docker
   ```
3. Set Docker environment to use Minikube's Docker daemon:
   ```bash
   # On Windows with PowerShell
   minikube -p minikube docker-env | Invoke-Expression
   ```
4. Build Docker images:
   ```bash
   # From project root
   cd backend
   docker build -t todo-backend:latest .
   cd ..
   
   cd frontend
   docker build -t todo-frontend:latest .
   cd ..
   ```
5. Deploy using Helm:
   ```bash
   cd k8s/helm/todo-app
   helm upgrade --install todo-app . --namespace todo-app --create-namespace --timeout=10m
   ```

6. Access the application:
   ```bash
   minikube service todo-frontend -n todo-app
   ```

For detailed instructions, refer to the `DEPLOYMENT_INSTRUCTIONS.md` file or run the automated deployment script:
```bash
.\deploy-k8s.ps1
```

## Project Structure

```
Full-stack-todo-app/
├── .spec-kit/           # Specification kit configuration
├── specs/              # Project specifications
├── frontend/           # Next.js frontend application
│   ├── app/            # App Router pages
│   ├── components/     # Reusable UI components
│   ├── contexts/       # React Context providers
│   ├── lib/            # Utility functions
│   └── styles/         # Global styles
├── backend/            # FastAPI backend application
│   ├── routes/         # API endpoints
│   ├── models/         # Database models
│   ├── migrations/     # Database migration scripts
│   └── ...
├── docker-compose.yml  # Docker Compose configuration
└── README.md           # This file
```

## API Documentation

The backend provides a RESTful API with comprehensive documentation available at `/docs` when running the development server.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.