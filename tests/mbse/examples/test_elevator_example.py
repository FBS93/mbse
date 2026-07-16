from __future__ import annotations

from mbse.examples.elevator import getProjectPath
from mbse.examples.elevator import startViewer
from mbse.model.project.project_registry import ProjectRegistry
from mbse.runtime.runtime import Runtime


def test_elevator_example_discovers_nested_activity_models() -> None:
  registry = ProjectRegistry.load(getProjectPath())

  assert [model.getDocumentId() for model in registry.iterExecutableModels()] == [
    "check_car_clearance",
    "choose_direction",
    "elevator_hsm",
    "operate_doors",
    "plan_trip",
    "travel_to_target",
    "wait_for_doorway_clearance",
  ]


def test_elevator_example_collects_then_delivers_one_passenger() -> None:
  runtime = Runtime()
  runtime.init(ProjectRegistry.load(getProjectPath()))
  runtime.play()

  runtime.sendEvent("request_elevator", {"floor": 4})

  assert runtime.getState() == {
    "id": "awaiting_destination",
    "label": "Awaiting destination",
  }
  assert runtime.getVariable("current_floor") == 4
  assert runtime.getVariable("pickup_floor") == 4

  runtime.sendEvent("select_destination", {"floor": 7})

  assert runtime.getState() == {"id": "idle", "label": "Idle"}
  assert runtime.getVariable("current_floor") == 7
  assert runtime.getVariable("destination_floor") == 7
  assert runtime.getVariable("direction") == "up"
  assert runtime.getVariable("doors_open") is False
  assert {entry["model_id"] for entry in runtime.getExecutionLog()} >= {
    "plan_trip",
    "choose_direction",
    "travel_to_target",
    "check_car_clearance",
    "operate_doors",
    "wait_for_doorway_clearance",
  }


def test_elevator_example_skips_travel_to_the_current_floor() -> None:
  runtime = Runtime()
  runtime.init(ProjectRegistry.load(getProjectPath()))
  runtime.play()

  runtime.sendEvent("request_elevator", {"floor": 0})
  runtime.sendEvent("select_destination", {"floor": 0})

  assert runtime.getState() == {
    "id": "awaiting_destination",
    "label": "Awaiting destination",
  }
  assert runtime.getVariable("current_floor") == 0


def test_elevator_example_enters_blocked_state_for_a_blocked_doorway() -> None:
  runtime = Runtime()
  runtime.init(ProjectRegistry.load(getProjectPath()))
  runtime.play()
  runtime.setVariable("doorway_clear", False)

  runtime.sendEvent("request_elevator", {"floor": 1})

  assert runtime.getState() == {"id": "blocked", "label": "Doorway blocked"}


def test_elevator_example_bubbles_emergency_stop_to_operational_parent() -> None:
  runtime = Runtime()
  runtime.init(ProjectRegistry.load(getProjectPath()))
  runtime.play()

  runtime.sendEvent("emergency_stop")

  assert runtime.getState() == {"id": "emergency", "label": "Emergency stop"}
  assert runtime.getVariable("emergency_active") is True

  runtime.sendEvent("reset")

  assert runtime.getState() == {"id": "idle", "label": "Idle"}
  assert runtime.getVariable("emergency_active") is False


def test_elevator_example_starts_viewer() -> None:
  server = startViewer()
  try:
    assert server.base_url.startswith("http://127.0.0.1:")
  finally:
    server.close()
