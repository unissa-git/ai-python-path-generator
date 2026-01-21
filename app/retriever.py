import yaml
import os

APP_DIR = os.path.dirname(os.path.abspath(__file__))
KB_PATH = os.path.join(APP_DIR, "knowledge_base", "python_topics.yaml")


def load_knowledge_base():
    with open(KB_PATH, "r") as f:
        return yaml.safe_load(f)


def retrieve_topics(subject, level):
    subject = subject.lower()
    level = level.lower()

    data = load_knowledge_base()
    return data.get(subject, {}).get(level, [])
