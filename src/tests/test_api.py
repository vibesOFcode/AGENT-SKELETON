"""This module defines an exemple of test"""

import pytest
from fastapi.testclient import TestClient

from monitor import MonitorTask
from monitor.log_parser import get_404_count, get_error_count, get_last_errors, get_most_visited_page, get_page_visit_count, get_unique_ip_count, parse_logs
from server import app

FAKE_LOG = """127.0.0.1 - - [09/Jan/2020:10:35:48 +0000] "GET /home HTTP/1.1" 200 1234
192.168.1.1 - - [09/Jan/2020:11:00:00 +0000] "GET /contact HTTP/1.1" 404 488
192.168.1.2 - - [09/Jan/2020:12:00:00 +0000] "GET /home HTTP/1.1" 200 1234
192.168.1.3 - - [09/Jan/2020:13:00:00 +0000] "GET /about HTTP/1.1" 500 212
192.168.1.4 - - [09/Jan/2020:14:00:00 +0000] "GET /home HTTP/1.1" 200 1234"""


class MonitorTaskFake(MonitorTask):
    """
    Monitor class to mock the real monitor
    Instead of using the real monitor that fetch data on the host
    we use a monitor that provide "fake" values to control the output
    and make deterministic test (deterministic = repeatable and known values)
    """

    interval: int = 0
    cpu_percent: tuple[str, str] = ("10", "12")
    num_cores: int = 3

    ram_total: float = 16000000000
    ram_used: float = 8000000000
    ram_percent: float = 50.0

    disk_total: float = 180000000000
    disk_used: float = 126000000000
    disk_percent: float = 70.0

    def __init__(self):
        self.top_processes = [
            {"pid": 1, "name": "python", "cpu_percent": 10.0, "memory_percent": 5.0},
            {"pid": 2, "name": "chrome", "cpu_percent": 5.0, "memory_percent": 3.0},
        ]

    def monitor(self):
        pass


@pytest.fixture
def fake_client():
    with TestClient(app) as client:
        yield client


def test_health(fake_client):
    response = fake_client.get("/health")
    assert response.status_code == 200


def test_get_cpu_usage(fake_client):
    # backup of the existing monitortask to restore it after the test
    save_app = app.state.monitortask
    # use fake monitor to have deterministic values
    app.state.monitortask = MonitorTaskFake()
    response = fake_client.get("/metrics/v1/cpu/usage")
    assert response.status_code == 200
    assert response.json() == [{"id": 0, "usage": "10"}, {"id": 1, "usage": "12"}]
    # restore monitortask for next test
    app.state.monitortask = save_app


def test_get_cpu_core(fake_client):
    response = fake_client.get("/metrics/v1/cpu/core")
    # we can test types but not values because they will change at each test.
    assert response.status_code == 200
    assert isinstance(response.json()["number"], int)


def test_get_ram_usage(fake_client):
    save_app = app.state.monitortask
    app.state.monitortask = MonitorTaskFake()
    response = fake_client.get("/metrics/v1/ram/usage")
    assert response.status_code == 200
    assert response.json() == {
        "total": 16000000000,
        "used": 8000000000,
        "percent": 50.0,
    }
    app.state.monitortask = save_app


def test_read_disk_metrics(fake_client):
    save_app = app.state.monitortask
    app.state.monitortask = MonitorTaskFake()
    response = fake_client.get("/metrics/v1/disk/usage")
    assert response.status_code == 200
    assert response.json() == {
        "total": 180000000000,
        "used": 126000000000,
        "percent": 70.0,
    }
    app.state.monitortask = save_app


def test_parse_logs():
    entries = parse_logs(FAKE_LOG)
    assert len(entries) == 5
    assert entries[0]["ip"] == "127.0.0.1"
    assert entries[0]["page"] == "/home"
    assert entries[0]["status"] == 200


def test_get_error_count():
    entries = parse_logs(FAKE_LOG)
    assert get_error_count(entries) == 2


def test_get_last_errors():
    entries = parse_logs(FAKE_LOG)
    errors = get_last_errors(entries)
    assert len(errors) == 2
    assert errors[0]["status"] == 404
    assert errors[1]["status"] == 500


def test_get_most_visited_page():
    entries = parse_logs(FAKE_LOG)
    assert get_most_visited_page(entries) == "/home"


def test_get_404_count():
    entries = parse_logs(FAKE_LOG)
    assert get_404_count(entries) == 1


def test_get_unique_ip_count():
    entries = parse_logs(FAKE_LOG)
    assert get_unique_ip_count(entries) == 5


def test_get_page_visit_count():
    entries = parse_logs(FAKE_LOG)
    counts = get_page_visit_count(entries)
    assert counts["/home"] == 3
    assert counts["/contact"] == 1


def test_get_static_info(fake_client):
    response = fake_client.get("/metrics/v1/info/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["hostname"], str)
    assert isinstance(data["cpu_cores"], int)
    assert isinstance(data["cpu_freq_mhz"], float)
    assert isinstance(data["ram_total"], int)


def test_get_top_processes(fake_client):
    save_app = app.state.monitortask
    app.state.monitortask = MonitorTaskFake()
    response = fake_client.get("/metrics/v1/processes/top")
    assert response.status_code == 200
    data = response.json()
    assert "processes" in data
    assert len(data["processes"]) == 2
    assert data["processes"][0]["name"] == "python"
    app.state.monitortask = save_app
