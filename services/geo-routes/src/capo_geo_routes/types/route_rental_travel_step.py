"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteRentalTravelStep``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.distance_meters
    import capo_geo_routes.types.duration_seconds
    import capo_geo_routes.types.route_continue_step_details
    import capo_geo_routes.types.route_exit_step_details
    import capo_geo_routes.types.route_keep_step_details
    import capo_geo_routes.types.route_ramp_step_details
    import capo_geo_routes.types.route_rental_travel_step_type
    import capo_geo_routes.types.route_roundabout_enter_step_details
    import capo_geo_routes.types.route_roundabout_exit_step_details
    import capo_geo_routes.types.route_roundabout_pass_step_details
    import capo_geo_routes.types.route_turn_step_details
    import capo_geo_routes.types.route_u_turn_step_details
    import capo_geo_routes.types.sensitive_string


class RouteRentalTravelStep(TypedDict, closed=True):
    continue_step_details: NotRequired[
        "capo_geo_routes.types.route_continue_step_details.RouteContinueStepDetails"
    ]
    distance: NotRequired["capo_geo_routes.types.distance_meters.DistanceMeters"]
    """<p>Distance of the step.</p> <p> <b>Unit</b>: <code>meters</code> </p>"""
    duration: "capo_geo_routes.types.duration_seconds.DurationSeconds"
    """<p>Duration of the step.</p> <p> <b>Unit</b>: <code>seconds</code> </p>"""
    exit_step_details: NotRequired[
        "capo_geo_routes.types.route_exit_step_details.RouteExitStepDetails"
    ]
    geometry_offset: NotRequired["int"]
    """<p>Offset in the leg geometry corresponding to the start of this step.</p>"""
    instruction: NotRequired["capo_geo_routes.types.sensitive_string.SensitiveString"]
    """<p>Brief description of the step in the requested language.</p>"""
    keep_step_details: NotRequired[
        "capo_geo_routes.types.route_keep_step_details.RouteKeepStepDetails"
    ]
    ramp_step_details: NotRequired[
        "capo_geo_routes.types.route_ramp_step_details.RouteRampStepDetails"
    ]
    roundabout_enter_step_details: NotRequired[
        "capo_geo_routes.types.route_roundabout_enter_step_details.RouteRoundaboutEnterStepDetails"
    ]
    roundabout_exit_step_details: NotRequired[
        "capo_geo_routes.types.route_roundabout_exit_step_details.RouteRoundaboutExitStepDetails"
    ]
    roundabout_pass_step_details: NotRequired[
        "capo_geo_routes.types.route_roundabout_pass_step_details.RouteRoundaboutPassStepDetails"
    ]
    turn_step_details: NotRequired[
        "capo_geo_routes.types.route_turn_step_details.RouteTurnStepDetails"
    ]
    type: (
        "capo_geo_routes.types.route_rental_travel_step_type.RouteRentalTravelStepType"
    )
    """<p>Type of the step.</p>"""
    u_turn_step_details: NotRequired[
        "capo_geo_routes.types.route_u_turn_step_details.RouteUTurnStepDetails"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteRentalTravelStep:
    out: RouteRentalTravelStep = {}  # type: ignore[typeddict-item]
    if data.get("ContinueStepDetails") is not None:
        import capo_geo_routes.types.route_continue_step_details

        out["continue_step_details"] = (
            capo_geo_routes.types.route_continue_step_details._deserialize_json(
                data["ContinueStepDetails"]
            )
        )
    if data.get("Distance") is not None:
        out["distance"] = data["Distance"]
    if data.get("Duration") is not None:
        out["duration"] = data["Duration"]
    else:
        out["duration"] = 0
    if data.get("ExitStepDetails") is not None:
        import capo_geo_routes.types.route_exit_step_details

        out["exit_step_details"] = (
            capo_geo_routes.types.route_exit_step_details._deserialize_json(
                data["ExitStepDetails"]
            )
        )
    if data.get("GeometryOffset") is not None:
        out["geometry_offset"] = data["GeometryOffset"]
    if data.get("Instruction") is not None:
        out["instruction"] = data["Instruction"]
    if data.get("KeepStepDetails") is not None:
        import capo_geo_routes.types.route_keep_step_details

        out["keep_step_details"] = (
            capo_geo_routes.types.route_keep_step_details._deserialize_json(
                data["KeepStepDetails"]
            )
        )
    if data.get("RampStepDetails") is not None:
        import capo_geo_routes.types.route_ramp_step_details

        out["ramp_step_details"] = (
            capo_geo_routes.types.route_ramp_step_details._deserialize_json(
                data["RampStepDetails"]
            )
        )
    if data.get("RoundaboutEnterStepDetails") is not None:
        import capo_geo_routes.types.route_roundabout_enter_step_details

        out["roundabout_enter_step_details"] = (
            capo_geo_routes.types.route_roundabout_enter_step_details._deserialize_json(
                data["RoundaboutEnterStepDetails"]
            )
        )
    if data.get("RoundaboutExitStepDetails") is not None:
        import capo_geo_routes.types.route_roundabout_exit_step_details

        out["roundabout_exit_step_details"] = (
            capo_geo_routes.types.route_roundabout_exit_step_details._deserialize_json(
                data["RoundaboutExitStepDetails"]
            )
        )
    if data.get("RoundaboutPassStepDetails") is not None:
        import capo_geo_routes.types.route_roundabout_pass_step_details

        out["roundabout_pass_step_details"] = (
            capo_geo_routes.types.route_roundabout_pass_step_details._deserialize_json(
                data["RoundaboutPassStepDetails"]
            )
        )
    if data.get("TurnStepDetails") is not None:
        import capo_geo_routes.types.route_turn_step_details

        out["turn_step_details"] = (
            capo_geo_routes.types.route_turn_step_details._deserialize_json(
                data["TurnStepDetails"]
            )
        )
    if data.get("Type") is not None:
        import capo_geo_routes.types.route_rental_travel_step_type

        out["type"] = (
            capo_geo_routes.types.route_rental_travel_step_type._deserialize_json(
                data["Type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_geo_routes.types.route_rental_travel_step_type.RouteRentalTravelStepType",
            "",
        )
    if data.get("UTurnStepDetails") is not None:
        import capo_geo_routes.types.route_u_turn_step_details

        out["u_turn_step_details"] = (
            capo_geo_routes.types.route_u_turn_step_details._deserialize_json(
                data["UTurnStepDetails"]
            )
        )
    return out


def _redact_sensitive(value: RouteRentalTravelStep) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "continue_step_details" in value:
        import capo_geo_routes.types.route_continue_step_details

        out["continue_step_details"] = (
            capo_geo_routes.types.route_continue_step_details._redact_sensitive(
                value["continue_step_details"]
            )
        )
    if "distance" in value:
        out["distance"] = "*** Sensitive Data Redacted ***"
    if "duration" in value:
        out["duration"] = "*** Sensitive Data Redacted ***"
    if "exit_step_details" in value:
        import capo_geo_routes.types.route_exit_step_details

        out["exit_step_details"] = (
            capo_geo_routes.types.route_exit_step_details._redact_sensitive(
                value["exit_step_details"]
            )
        )
    if "instruction" in value:
        out["instruction"] = "*** Sensitive Data Redacted ***"
    if "keep_step_details" in value:
        import capo_geo_routes.types.route_keep_step_details

        out["keep_step_details"] = (
            capo_geo_routes.types.route_keep_step_details._redact_sensitive(
                value["keep_step_details"]
            )
        )
    if "ramp_step_details" in value:
        import capo_geo_routes.types.route_ramp_step_details

        out["ramp_step_details"] = (
            capo_geo_routes.types.route_ramp_step_details._redact_sensitive(
                value["ramp_step_details"]
            )
        )
    if "roundabout_enter_step_details" in value:
        import capo_geo_routes.types.route_roundabout_enter_step_details

        out["roundabout_enter_step_details"] = (
            capo_geo_routes.types.route_roundabout_enter_step_details._redact_sensitive(
                value["roundabout_enter_step_details"]
            )
        )
    if "roundabout_exit_step_details" in value:
        import capo_geo_routes.types.route_roundabout_exit_step_details

        out["roundabout_exit_step_details"] = (
            capo_geo_routes.types.route_roundabout_exit_step_details._redact_sensitive(
                value["roundabout_exit_step_details"]
            )
        )
    if "roundabout_pass_step_details" in value:
        import capo_geo_routes.types.route_roundabout_pass_step_details

        out["roundabout_pass_step_details"] = (
            capo_geo_routes.types.route_roundabout_pass_step_details._redact_sensitive(
                value["roundabout_pass_step_details"]
            )
        )
    if "turn_step_details" in value:
        import capo_geo_routes.types.route_turn_step_details

        out["turn_step_details"] = (
            capo_geo_routes.types.route_turn_step_details._redact_sensitive(
                value["turn_step_details"]
            )
        )
    if "type" in value:
        out["type"] = "*** Sensitive Data Redacted ***"
    if "u_turn_step_details" in value:
        import capo_geo_routes.types.route_u_turn_step_details

        out["u_turn_step_details"] = (
            capo_geo_routes.types.route_u_turn_step_details._redact_sensitive(
                value["u_turn_step_details"]
            )
        )
    return out
