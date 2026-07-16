"""Action-language handlers for the packaged elevator example."""

from __future__ import annotations


def capturePickupFloor(ctx) -> None:
  """Store the floor where the passenger requested service."""

  ctx.pickup_floor = ctx.event_parameters["floor"]
  ctx.target_floor = ctx.pickup_floor


def captureDestinationFloor(ctx) -> None:
  """Store the floor selected from inside the elevator."""

  ctx.destination_floor = ctx.event_parameters["floor"]
  ctx.target_floor = ctx.destination_floor


def requestedFloorIsCurrent(ctx) -> bool:
  """Return whether an event requests the elevator's current floor."""

  return ctx.event_parameters["floor"] == ctx.current_floor


def setPickupPhase(ctx) -> None:
  """Mark the shared service cycle as a passenger pickup."""

  ctx.service_phase = "pickup"


def setDeliveryPhase(ctx) -> None:
  """Mark the shared service cycle as a passenger delivery."""

  ctx.service_phase = "delivery"


def isPickupPhase(ctx) -> bool:
  """Return whether the completed door cycle belongs to a pickup."""

  return ctx.service_phase == "pickup"


def queueTripReady(ctx) -> None:
  """Continue from trip planning to travel."""

  ctx.send_event("trip_ready")


def queueArrival(ctx) -> None:
  """Continue from travel to the door cycle."""

  ctx.send_event("arrived")


def queueDoorResult(ctx) -> None:
  """Advance or block the HSM according to the nested door Activity result."""

  ctx.send_event("doors_ready" if ctx.result else "doorway_blocked")


def targetIsAboveCurrent(ctx) -> bool:
  """Return whether the elevator must travel upward."""

  return ctx.target_floor > ctx.current_floor


def setDirectionUp(ctx) -> None:
  """Record upward travel."""

  ctx.direction = "up"


def setDirectionDown(ctx) -> None:
  """Record downward travel."""

  ctx.direction = "down"


def isCarClear(ctx) -> None:
  """Return whether movement is permitted through the shared result variable."""

  ctx.result = not ctx.emergency_active


def moveToTargetFloor(ctx) -> None:
  """Complete the simulated movement."""

  ctx.current_floor = ctx.target_floor


def isDoorwayClear(ctx) -> None:
  """Return whether the door sequence may run."""

  ctx.result = ctx.doorway_clear


def openDoors(ctx) -> None:
  """Record an open-door phase."""

  ctx.doors_open = True


def closeDoors(ctx) -> None:
  """Record a completed door cycle."""

  ctx.doors_open = False


def activateEmergency(ctx) -> None:
  """Stop future movement until reset."""

  ctx.emergency_active = True


def clearEmergency(ctx) -> None:
  """Return the controller to normal operation."""

  ctx.emergency_active = False
