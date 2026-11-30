import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from app import app


def test_health():
    reponse = app.test_client().get("/health")
    assert reponse.status_code == 200


def test_abonnes():
    reponse = app.test_client().get("/abonnes")
    assert reponse.status_code == 200
    assert len(reponse.get_json()) >= 1
