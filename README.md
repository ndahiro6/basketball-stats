# basketball-stats

This repo is for a small app I am creating for myself that will keep track of Caitlin Clark's and Lebron James' stats, my favorite active players of the professional world. The backend is written in Python FastAPI, whereas the frontend is React with TypeScript.

## Repository Structure

```
basketball-stats/
├── backend/
│   ├── api/                 # FastAPI application
│   │   ├── app.py           # FastAPI app entry
│   │   ├── database.py      # DB engine/session setup
│   │   ├── models.py        # SQLAlchemy models
│   │   ├── routes.py        # API routes
│   │   └── utils.py         # Helper utilities
│   ├── migrations/          # Alembic migrations
│   ├── tests/               # Backend tests
│   ├── docker-compose.yaml  # Postgres + pgAdmin
│   └── start.sh             # Backend start helper
├── frontend/
│   └── src/
│       ├── components/      # Reusable React components
│       ├── constants/       # Player data and type definitions
│       ├── pages/           # Page components
│       └── App.tsx          # Main app with routing
└── README.md
```

## Getting Started

### Frontend init
```bash
cd frontend
npm install
npm run dev
```

### Backend init
```bash
cd backend
docker compose up -d
./start.sh api
```

## Navigation

- **Home** (`/`) - Welcome page with overview
- **LeBron James** (`/lebron-james`) - LeBron's stats and info
- **Caitlin Clark** (`/caitlin-clark`) - Caitlin's stats and info
