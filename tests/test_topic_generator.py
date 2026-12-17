from app.services.topic_generator import TOPICS, generate_topic


def test_generate_topic_returns_a_prompt_for_professional():
    assert generate_topic("professional") in TOPICS["professional"]


def test_unknown_category_falls_back_to_party():
    assert generate_topic("unknown") in TOPICS["party"]
