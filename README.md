# Docker + DevOps Project 🐳

A full-stack application demonstrating Docker containerization with a Python FastAPI backend, Nginx frontend, and PostgreSQL database, all orchestrated with Docker Compose.

## Project Architecture

```
📦 dockerProject
├── 📁 backend/          # Python FastAPI application
│   ├── Dockerfile       # Backend container definition
│   ├── main.py          # FastAPI application endpoints
│   ├── models.py        # Database models
│   └── requirements.txt  # Python dependencies
├── 📁 frontend/         # Nginx web server
│   ├── Dockerfile       # Frontend container definition
│   └── default.conf     # Nginx configuration
└── docker-compose.yml   # Orchestration file for all services
```

## Technology Stack

- **Backend**: FastAPI (Python 3.10) on Uvicorn
- **Frontend**: Nginx web server
- **Database**: PostgreSQL 15
- **Orchestration**: Docker Compose
- **ORM**: SQLAlchemy

## Prerequisites

Before you begin, ensure you have the following installed:

1. **Docker** (v20.10+)
   - [Install Docker](https://docs.docker.com/get-docker/)

2. **Docker Compose** (v2.0+)
   - Usually comes with Docker Desktop
   - Verify installation: `docker-compose --version`

3. **Git** (for cloning the repository)
   - [Install Git](https://git-scm.com/downloads)

4. **Browser** (for accessing the application)
   - Chrome, Firefox, Safari, or any modern browser

---

## Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/sagarpyakurel/dockerProject.git
cd dockerProject
```

### Step 2: Verify Project Structure

Ensure your project has the following structure:

```
dockerProject/
├── backend/
│   ├── Dockerfile
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   └── __pycache__/
├── frontend/
│   ├── Dockerfile
│   └── default.conf
├── docker-compose.yml
└── .gitignore
```

### Step 3: Understand the docker-compose.yml

The `docker-compose.yml` file defines three services:

| Service | Port | Purpose |
|---------|------|---------|
| **backend** | 8000 | FastAPI application |
| **frontend** | 8080 | Nginx reverse proxy |
| **db** | 5432 | PostgreSQL database |

**Configuration Details:**
- Backend connects to database at `postgresql://postgres:pass123@db:5432/devopsdb`
- Frontend depends on backend before starting
- Database volume `pgdata` persists data across container restarts

---

## Running the Project

### Option 1: Using Docker Compose (Recommended)

#### Start All Services:

```bash
# Navigate to project directory
cd dockerProject

# Build and start all containers
docker-compose up --build

# Or run in detached mode (background)
docker-compose up -d --build
```

**What happens:**
1. Docker builds the backend image from `backend/Dockerfile`
2. Docker builds the frontend image from `frontend/Dockerfile`
3. PostgreSQL container starts with initial database
4. All three services connect to the same network
5. Services are ready when you see: `Application startup complete`

#### Stop All Services:

```bash
docker-compose down
```

#### View Running Containers:

```bash
docker ps
```

You should see three running containers:
- `B_app` (Backend)
- `F_app` (Frontend)
- `DB_app` (PostgreSQL)

---

### Option 2: Manual Docker Commands (Advanced)

If you prefer building images separately:

```bash
# Build backend image
docker build -t myapp_backend_image ./backend

# Build frontend image
docker build -t myapp_frontend_image ./frontend

# Run database
docker run -d --name DB_app \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=pass123 \
  -e POSTGRES_DB=devopsdb \
  -p 5432:5432 \
  postgres:15

# Run backend
docker run -d --name B_app \
  -e DATABASE_URL=postgresql://postgres:pass123@db:5432/devopsdb \
  -p 8000:8000 \
  myapp_backend_image

# Run frontend
docker run -d --name F_app \
  -p 8080:80 \
  myapp_frontend_image
```

---

## Accessing the Application in Browser

### Backend API (FastAPI)

**URL:** `http://localhost:8000`

**Available Endpoints:**

1. **Home Endpoint**
   ```
   GET http://localhost:8000/
   ```
   Response: `{"message": "Docker + DevOps Project Running!"}`

2. **Database Check**
   ```
   GET http://localhost:8000/db-check
   ```
   Response: `{"db_status": "connected", "result": [[1]]}`
   
   *Use this to verify database connectivity*

3. **Add User (POST)**
   ```
   POST http://localhost:8000/add-user?name=JohnDoe
   ```
   Response: `{"status": "user added"}`

**Alternative - Using curl:**

```bash
# Check if backend is running
curl http://localhost:8000/

# Check database connection
curl http://localhost:8000/db-check

# Add a new user
curl -X POST "http://localhost:8000/add-user?name=Alice"
```

**FastAPI Interactive Docs:**
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

These provide interactive API documentation and allow you to test endpoints directly.

---

### Frontend (Nginx)

**URL:** `http://localhost:8080`

The frontend is served through Nginx, which can be used to serve static files or act as a reverse proxy to the backend.

---

## Docker Concepts Explained

### What is Docker?

Docker is a containerization platform that packages your application with all its dependencies into a standardized unit called a **container**.

### Key Docker Concepts:

| Concept | Explanation |
|---------|-------------|
| **Image** | A blueprint/template for creating containers (like a recipe) |
| **Container** | A running instance of an image (like a prepared dish) |
| **Dockerfile** | A text file with instructions to build an image |
| **Docker Compose** | A tool to define and run multiple containers as services |
| **Volume** | Persistent storage for container data |
| **Network** | Communication layer between containers |

### How This Project Uses Docker:

1. **Backend Dockerfile** builds a Python 3.10 environment with FastAPI
2. **Frontend Dockerfile** sets up Nginx web server
3. **docker-compose.yml** orchestrates all three services to work together
4. **Database volume** (`pgdata`) ensures data persists even after container restart

---

## Troubleshooting

### Container Won't Start?

```bash
# View container logs
docker-compose logs backend
docker-compose logs frontend
docker-compose logs db

# View specific container log in real-time
docker-compose logs -f backend
```

### Port Already in Use?

If port 8000, 8080, or 5432 is already in use:

Edit `docker-compose.yml`:
```yaml
# Change port mapping from "8000:8000" to "9000:8000"
ports:
  - "9000:8000"  # Now access at http://localhost:9000
```

### Database Connection Error?

```bash
# Check if database is running
docker-compose ps

# Verify database credentials
docker-compose logs db

# Try connecting directly
psql -h localhost -U postgres -d devopsdb -p 5432
# Password: pass123
```

### Want to Rebuild from Scratch?

```bash
# Remove all containers and volumes
docker-compose down -v

# Rebuild and start fresh
docker-compose up --build
```

---

## Useful Docker Compose Commands

```bash
# Start services in background
docker-compose up -d

# View running services
docker-compose ps

# View logs of all services
docker-compose logs

# View logs of specific service
docker-compose logs -f backend

# Stop all services
docker-compose stop

# Start stopped services
docker-compose start

# Remove containers and volumes
docker-compose down -v

# Execute command in running container
docker-compose exec backend python -c "print('Hello')"

# Rebuild specific service
docker-compose up --build backend
```

---

## Development Workflow

### Making Changes to Backend:

1. Edit `backend/main.py` or other Python files
2. Rebuild the backend container:
   ```bash
   docker-compose up --build backend
   ```
3. Backend restarts with new changes
4. Access at `http://localhost:8000`

### Making Changes to Frontend:

1. Edit `frontend/default.conf` or add static files
2. Rebuild:
   ```bash
   docker-compose up --build frontend
   ```
3. Access at `http://localhost:8080`

### Adding Dependencies:

1. Add new package to `backend/requirements.txt`
2. Rebuild:
   ```bash
   docker-compose up --build backend
   ```

---

## Production Considerations

- Use environment variables for sensitive data instead of hardcoding credentials
- Set proper database backups and snapshots
- Use production-grade web servers in frontend
- Add health checks to docker-compose.yml
- Use Docker secrets for credential management
- Implement proper logging and monitoring
- Consider using Kubernetes instead of Docker Compose for large deployments

---

## Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Nginx Documentation](https://nginx.org/en/docs/)

---

## Project Status

✅ Backend API running  
✅ Frontend Nginx server running  
✅ PostgreSQL database connected  
✅ Docker Compose orchestration working  

---

## License

This project is open source and available for educational purposes.

## Author

Created by **sagarpyakurel**

---

## Quick Start (TL;DR)

```bash
# Clone
git clone https://github.com/sagarpyakurel/dockerProject.git
cd dockerProject

# Run
docker-compose up --build

# Access
# Backend API: http://localhost:8000
# Swagger Docs: http://localhost:8000/docs
# Frontend: http://localhost:8080
```

**Happy containerizing! 🐳**
