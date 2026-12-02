
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import billRoute,  stockRoute, studentRoutes, supplierRoute , loginRoute
from routes import workerRoutes, itemRoute, purchaseRoute 

import uvicorn

app = FastAPI()

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routes
app.include_router(studentRoutes.router, prefix="/student", tags=["Student"])
app.include_router(workerRoutes.router, prefix="/worker", tags=["Worker"])
app.include_router(itemRoute.router, prefix="/item", tags=["Item"])
app.include_router(supplierRoute.router, prefix="/supplier", tags=["Supplier"])
app.include_router(purchaseRoute.router, prefix="/purchase", tags=["Purchase"])
app.include_router(billRoute.router, prefix="/bill", tags=["Bill"])
app.include_router(stockRoute.router, prefix="/stock", tags=["Stock"])
app.include_router(loginRoute.router, prefix="/login", tags=["Login"])


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
