import os
import re
import psycopg
import time
from functools import wraps
from flask import Flask, request, jsonify, session, render_template, g
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db, close_db, init_db
from models import SLAService, TroubleshootingBot
from flasgger import Swagger


# ================= FLASK APPLICATION =================

app = Flask(__name__)

app.config.from_object('config.Config')

app.teardown_appcontext(close_db)


# ================= SWAGGER CONFIGURATION =================

swagger_config = {

    "headers": [],

    "specs": [
        {
            "endpoint": "apispec",

            "route": "/apispec.json",

            "rule_filter": lambda rule: (
                rule.rule.startswith("/api/")
            ),

            "model_filter": lambda tag: True
        }
    ],

    "static_url_path": "/flasgger_static",

    "swagger_ui": True,

    "specs_route": "/docs/"
}


# ================= SWAGGER INFORMATION =================

swagger_template = {

    "swagger": "2.0",

    "info": {

        "title": "IncidentIQ REST API",

        "description": (
            "Incident Management and Production Support System. "
            "Built using Python Flask and PostgreSQL. "
            "Supports Admin and Engineer authentication, "
            "incident management, SLA monitoring, "
            "application monitoring, and chatbot APIs."
        ),

        "version": "1.0.0",

        "contact": {
            "name": "IncidentIQ Development Team"
        }
    },

    "basePath": "/",

    "schemes": ["http"]
}


# ================= INITIALIZE SWAGGER =================

swagger = Swagger(
    app,
    config=swagger_config,
    template=swagger_template
)
