from flask import Flask, jsonify
from flask_cors import CORS

# ==========================================
# ROUTES
# ==========================================

from routes.auth import auth_bp
from routes.trips import trips_bp
from routes.cities import cities_bp
from routes.activities import activities_bp
from routes.budget import budget_bp
from routes.sharing import sharing_bp
from routes.safety import safety_bp


# ==========================================
# CREATE FLASK APP
# ==========================================

app = Flask(__name__)

# Allow frontend to communicate with backend
CORS(app)


# ==========================================
# HOME
# ==========================================

@app.route("/")
def home():

    return jsonify({
        "message": "🌍 GlobeTrotter Backend is running!",
        "status": "success"
    })


# ==========================================
# HEALTH CHECK
# ==========================================

@app.route("/api/health")
def health():

    return jsonify({
        "status": "healthy",
        "service": "GlobeTrotter API"
    })


# ==========================================
# AUTH ROUTES
# ==========================================

app.register_blueprint(
    auth_bp,
    url_prefix="/api/auth"
)


# ==========================================
# TRIPS ROUTES
# ==========================================

app.register_blueprint(
    trips_bp,
    url_prefix="/api/trips"
)


# ==========================================
# CITIES ROUTES
# ==========================================

app.register_blueprint(
    cities_bp,
    url_prefix="/api/cities"
)


# ==========================================
# ACTIVITIES ROUTES
# ==========================================

app.register_blueprint(
    activities_bp,
    url_prefix="/api/activities"
)


# ==========================================
# BUDGET ROUTES
# ==========================================

app.register_blueprint(
    budget_bp,
    url_prefix="/api/budget"
)


# ==========================================
# SHARING ROUTES
# ==========================================

app.register_blueprint(
    sharing_bp,
    url_prefix="/api/sharing"
)


# ==========================================
# SAFETY ROUTES
# ==========================================

app.register_blueprint(
    safety_bp,
    url_prefix="/api/safety"
)


# ==========================================
# START SERVER
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )