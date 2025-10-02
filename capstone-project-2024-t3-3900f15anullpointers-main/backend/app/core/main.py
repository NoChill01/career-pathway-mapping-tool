import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


from fastapi import FastAPI
import uvicorn

from fastapi import APIRouter
from routes import jobtype, sectors, subsectors, demand, func_area, skills, jobfam, similarity, jobroles, login, webScraper

from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

api_router = APIRouter()

# Include all routers from routes
api_router.include_router(
    jobroles.router, prefix="/api/jobroles", tags=["jobroles"])
api_router.include_router(
    sectors.router, prefix="/api/sectors", tags=["sectors"])
api_router.include_router(
    subsectors.router, prefix="/api/subsectors", tags=["subsectors"])


api_router.include_router(
    func_area.router, prefix="/api/func_area", tags=["func_area"])
api_router.include_router(skills.router, prefix="/api/skills", tags=["skills"])
api_router.include_router(
    jobfam.router, prefix="/api/jobfamily", tags=["jobfamily"])


api_router.include_router(
    jobtype.router, prefix="/api/jobtype", tags=["jobtype"])

api_router.include_router(demand.router, prefix="/api/demand", tags=["demand"])

api_router.include_router(
    similarity.router, prefix="/api/similarity", tags=["similarity"])

api_router.include_router(
    webScraper.router, prefix="/api/webscraper", tags=["webscraper"])


api_router.include_router(
    login.router, prefix="/api/login", tags=["login"])

# Add middleware to allow CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

# Run the app
def main(argv=sys.argv[1:]):
    try:
        uvicorn.run("main:app", host="0.0.0.0", port=3001, reload=True)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
