from flask import Blueprint, jsonify, request

from app.services.topic_generator import generate_topic

api = Blueprint("api", __name__)


@api.route("/api/topic")
def topic():
    category = request.args.get("category", "party")
    return jsonify({"topic": generate_topic(category)})
