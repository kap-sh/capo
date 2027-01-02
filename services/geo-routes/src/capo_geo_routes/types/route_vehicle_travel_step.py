"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteVehicleTravelStep``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.distance_meters
    import capo_geo_routes.types.duration_seconds
    import capo_geo_routes.types.localized_string_list
    import capo_geo_routes.types.route_continue_highway_step_details
    import capo_geo_routes.types.route_continue_step_details
    import capo_geo_routes.types.route_enter_highway_step_details
    import capo_geo_routes.types.route_exit_step_details
    import capo_geo_routes.types.route_keep_step_details
    import capo_geo_routes.types.route_ramp_step_details
    import capo_geo_routes.types.route_road
    import capo_geo_routes.types.route_roundabout_enter_step_details
    import capo_geo_routes.types.route_roundabout_exit_step_details
    import capo_geo_routes.types.route_roundabout_pass_step_details
    import capo_geo_routes.types.route_signpost
    import capo_geo_routes.types.route_turn_step_details
    import capo_geo_routes.types.route_u_turn_step_details
    import capo_geo_routes.types.route_vehicle_travel_step_type
    import capo_geo_routes.types.sensitive_string


class RouteVehicleTravelStep(TypedDict, closed=True):
    continue_highway_step_details: NotRequired[
        "capo_geo_routes.types.route_continue_highway_step_details.RouteContinueHighwayStepDetails"
    ]
    """<p>Details that are specific to a Continue Highway step.</p>"""
    continue_step_details: NotRequired[
        "capo_geo_routes.types.route_continue_step_details.RouteContinueStepDetails"
    ]
    """<p>Details that are specific to a Continue step.</p>"""
    current_road: NotRequired["capo_geo_routes.types.route_road.RouteRoad"]
    """<p>Details of the current road.</p>"""
    distance: "capo_geo_routes.types.distance_meters.DistanceMeters"
    """<p>Distance of the step.</p>"""
    duration: "capo_geo_routes.types.duration_seconds.DurationSeconds"
    """<p>Duration of the step.</p> <p> <b>Unit</b>: <code>seconds</code> </p>"""
    enter_highway_step_details: NotRequired[
        "capo_geo_routes.types.route_enter_highway_step_details.RouteEnterHighwayStepDetails"
    ]
    """<p>Details that are specific to a Enter Highway step.</p>"""
    exit_number: NotRequired[
        "capo_geo_routes.types.localized_string_list.LocalizedStringList"
    ]
    """<p>Exit number of the road exit, if applicable.</p>"""
    exit_step_details: NotRequired[
        "capo_geo_routes.types.route_exit_step_details.RouteExitStepDetails"
    ]
    """<p>Details that are specific to a Roundabout Exit step.</p>"""
    geometry_offset: NotRequired["int"]
    """<p>Offset in the leg geometry corresponding to the start of this step.</p>"""
    instruction: NotRequired["capo_geo_routes.types.sensitive_string.SensitiveString"]
    """<p>Brief description of the step in the requested language.</p> <note> <p>Only available when the TravelStepType is Default.</p> </note>"""
    keep_step_details: NotRequired[
        "capo_geo_routes.types.route_keep_step_details.RouteKeepStepDetails"
    ]
    """<p>Details that are specific to a Keep step.</p>"""
    next_road: NotRequired["capo_geo_routes.types.route_road.RouteRoad"]
    """<p>Details of the next road. See RouteRoad for details of sub-attributes.</p>"""
    ramp_step_details: NotRequired[
        "capo_geo_routes.types.route_ramp_step_details.RouteRampStepDetails"
    ]
    """<p>Details that are specific to a Ramp step.</p>"""
    roundabout_enter_step_details: NotRequired[
        "capo_geo_routes.types.route_roundabout_enter_step_details.RouteRoundaboutEnterStepDetails"
    ]
    """<p>Details that are specific to a Roundabout Enter step.</p>"""
    roundabout_exit_step_details: NotRequired[
        "capo_geo_routes.types.route_roundabout_exit_step_details.RouteRoundaboutExitStepDetails"
    ]
    """<p>Details that are specific to a Roundabout Exit step.</p>"""
    roundabout_pass_step_details: NotRequired[
        "capo_geo_routes.types.route_roundabout_pass_step_details.RouteRoundaboutPassStepDetails"
    ]
    """<p>Details that are specific to a Roundabout Pass step.</p>"""
    signpost: NotRequired["capo_geo_routes.types.route_signpost.RouteSignpost"]
    """<p>Sign post information of the action, applicable only for TurnByTurn steps. See RouteSignpost for details of sub-attributes.</p>"""
    turn_step_details: NotRequired[
        "capo_geo_routes.types.route_turn_step_details.RouteTurnStepDetails"
    ]
    """<p>Details that are specific to a Turn step.</p>"""
    type: "capo_geo_routes.types.route_vehicle_travel_step_type.RouteVehicleTravelStepType"
    """<p>Type of the step.</p>"""
    u_turn_step_details: NotRequired[
        "capo_geo_routes.types.route_u_turn_step_details.RouteUTurnStepDetails"
    ]
    """<p>Details that are specific to a Turn step.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteVehicleTravelStep:
    out: RouteVehicleTravelStep = {}  # type: ignore[typeddict-item]
    if data.get("ContinueHighwayStepDetails") is not None:
        import capo_geo_routes.types.route_continue_highway_step_details

        out["continue_highway_step_details"] = (
            capo_geo_routes.types.route_continue_highway_step_details._deserialize_json(
                data["ContinueHighwayStepDetails"]
            )
        )
    if data.get("ContinueStepDetails") is not None:
        import capo_geo_routes.types.route_continue_step_details

        out["continue_step_details"] = (
            capo_geo_routes.types.route_continue_step_details._deserialize_json(
                data["ContinueStepDetails"]
            )
        )
    if data.get("CurrentRoad") is not None:
        import capo_geo_routes.types.route_road

        out["current_road"] = capo_geo_routes.types.route_road._deserialize_json(
            data["CurrentRoad"]
        )
    if data.get("Distance") is not None:
        out["distance"] = data["Distance"]
    else:
        out["distance"] = 0
    if data.get("Duration") is not None:
        out["duration"] = data["Duration"]
    else:
        out["duration"] = 0
    if data.get("EnterHighwayStepDetails") is not None:
        import capo_geo_routes.types.route_enter_highway_step_details

        out["enter_highway_step_details"] = (
            capo_geo_routes.types.route_enter_highway_step_details._deserialize_json(
                data["EnterHighwayStepDetails"]
            )
        )
    if data.get("ExitNumber") is not None:
        import capo_geo_routes.types.localized_string_list

        out["exit_number"] = (
            capo_geo_routes.types.localized_string_list._deserialize_json(
                data["ExitNumber"]
            )
        )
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
    if data.get("NextRoad") is not None:
        import capo_geo_routes.types.route_road

        out["next_road"] = capo_geo_routes.types.route_road._deserialize_json(
            data["NextRoad"]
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
    if data.get("Signpost") is not None:
        import capo_geo_routes.types.route_signpost

        out["signpost"] = capo_geo_routes.types.route_signpost._deserialize_json(
            data["Signpost"]
        )
    if data.get("TurnStepDetails") is not None:
        import capo_geo_routes.types.route_turn_step_details

        out["turn_step_details"] = (
            capo_geo_routes.types.route_turn_step_details._deserialize_json(
                data["TurnStepDetails"]
            )
        )
    if data.get("Type") is not None:
        import capo_geo_routes.types.route_vehicle_travel_step_type

        out["type"] = (
            capo_geo_routes.types.route_vehicle_travel_step_type._deserialize_json(
                data["Type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_geo_routes.types.route_vehicle_travel_step_type.RouteVehicleTravelStepType",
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


def _redact_sensitive(value: RouteVehicleTravelStep) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "continue_highway_step_details" in value:
        import capo_geo_routes.types.route_continue_highway_step_details

        out["continue_highway_step_details"] = (
            capo_geo_routes.types.route_continue_highway_step_details._redact_sensitive(
                value["continue_highway_step_details"]
            )
        )
    if "continue_step_details" in value:
        import capo_geo_routes.types.route_continue_step_details

        out["continue_step_details"] = (
            capo_geo_routes.types.route_continue_step_details._redact_sensitive(
                value["continue_step_details"]
            )
        )
    if "current_road" in value:
        import capo_geo_routes.types.route_road

        out["current_road"] = capo_geo_routes.types.route_road._redact_sensitive(
            value["current_road"]
        )
    if "distance" in value:
        out["distance"] = "*** Sensitive Data Redacted ***"
    if "duration" in value:
        out["duration"] = "*** Sensitive Data Redacted ***"
    if "enter_highway_step_details" in value:
        import capo_geo_routes.types.route_enter_highway_step_details

        out["enter_highway_step_details"] = (
            capo_geo_routes.types.route_enter_highway_step_details._redact_sensitive(
                value["enter_highway_step_details"]
            )
        )
    if "exit_number" in value:
        import capo_geo_routes.types.localized_string_list

        out["exit_number"] = (
            capo_geo_routes.types.localized_string_list._redact_sensitive(
                value["exit_number"]
            )
        )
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
    if "next_road" in value:
        import capo_geo_routes.types.route_road

        out["next_road"] = capo_geo_routes.types.route_road._redact_sensitive(
            value["next_road"]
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
    if "signpost" in value:
        import capo_geo_routes.types.route_signpost

        out["signpost"] = capo_geo_routes.types.route_signpost._redact_sensitive(
            value["signpost"]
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
