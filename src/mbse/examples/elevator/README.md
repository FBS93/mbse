# Elevator Example

This packaged example models one elevator serving a floor request. It is a
small, runnable viewer demonstration rather than a production elevator design.

Run it after installing `mbse`:

```bash
mbse-example-view
```

Send `Request elevator` with a pickup floor, then `Select destination` once the
viewer reaches `Awaiting destination`. Follow execution with step into, step
over, and step out.

## Use Case

The HSM has an `operational` composite state with one nested `servicing` cycle:
`planning`, `travelling`, and `doors`. The shared `service_phase` Context value
uses that cycle first for pickup and then for delivery.

The service cycle invokes nested Activities to plan the trip, choose a
direction, verify movement clearance, travel, and operate the doors.
Clearance Activities set the shared `result` variable, which their parent
decisions use. Requests for the current floor open the pickup doors directly;
selecting the current floor does not start a delivery trip.

`emergency_stop` is handled by `operational`, not by its leaf states. Sending
it while any operational child is active demonstrates HSM event bubbling to the
shared parent transition. A blocked door sequence enters `Doorway blocked`.
`reset` exits either that state or `Emergency stop`.

This demonstrates HSM events, shared Context variables, model executable
references, nested runtime frames, and viewer model navigation. The authored
models and handler implementation remain the source of truth.

Related documentation: [Model Layer](../../model/doc/model.md),
[Runtime Layer](../../runtime/doc/runtime.md), and
[Viewer Server](../../../../mbse_web_viewer/server/doc/server.md).
