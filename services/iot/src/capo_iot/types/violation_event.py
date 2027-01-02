"""Generated from Smithy shape ``com.amazonaws.iot#ViolationEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.behavior
    import capo_iot.types.device_defender_thing_name
    import capo_iot.types.metric_value
    import capo_iot.types.security_profile_name
    import capo_iot.types.timestamp
    import capo_iot.types.verification_state
    import capo_iot.types.verification_state_description
    import capo_iot.types.violation_event_additional_info
    import capo_iot.types.violation_event_type
    import capo_iot.types.violation_id


class ViolationEvent(TypedDict, closed=True):
    violation_id: NotRequired["capo_iot.types.violation_id.ViolationId"]
    """<p>The ID of the violation event.</p>"""
    thing_name: NotRequired[
        "capo_iot.types.device_defender_thing_name.DeviceDefenderThingName"
    ]
    """<p>The name of the thing responsible for the violation event.</p>"""
    security_profile_name: NotRequired[
        "capo_iot.types.security_profile_name.SecurityProfileName"
    ]
    """<p>The name of the security profile whose behavior was violated.</p>"""
    behavior: NotRequired["capo_iot.types.behavior.Behavior"]
    """<p>The behavior that was violated.</p>"""
    metric_value: NotRequired["capo_iot.types.metric_value.MetricValue"]
    """<p>The value of the metric (the measurement).</p>"""
    violation_event_additional_info: NotRequired[
        "capo_iot.types.violation_event_additional_info.ViolationEventAdditionalInfo"
    ]
    """<p> The details of a violation event. </p>"""
    violation_event_type: NotRequired[
        "capo_iot.types.violation_event_type.ViolationEventType"
    ]
    """<p>The type of violation event.</p>"""
    verification_state: NotRequired[
        "capo_iot.types.verification_state.VerificationState"
    ]
    """<p>The verification state of the violation (detect alarm).</p>"""
    verification_state_description: NotRequired[
        "capo_iot.types.verification_state_description.VerificationStateDescription"
    ]
    """<p>The description of the verification state of the violation.</p>"""
    violation_event_time: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The time the violation event occurred.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ViolationEvent:
    out: ViolationEvent = {}  # type: ignore[typeddict-item]
    if data.get("violationId") is not None:
        out["violation_id"] = data["violationId"]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    if data.get("securityProfileName") is not None:
        out["security_profile_name"] = data["securityProfileName"]
    if data.get("behavior") is not None:
        import capo_iot.types.behavior

        out["behavior"] = capo_iot.types.behavior._deserialize_json(data["behavior"])
    if data.get("metricValue") is not None:
        import capo_iot.types.metric_value

        out["metric_value"] = capo_iot.types.metric_value._deserialize_json(
            data["metricValue"]
        )
    if data.get("violationEventAdditionalInfo") is not None:
        import capo_iot.types.violation_event_additional_info

        out["violation_event_additional_info"] = (
            capo_iot.types.violation_event_additional_info._deserialize_json(
                data["violationEventAdditionalInfo"]
            )
        )
    if data.get("violationEventType") is not None:
        import capo_iot.types.violation_event_type

        out["violation_event_type"] = (
            capo_iot.types.violation_event_type._deserialize_json(
                data["violationEventType"]
            )
        )
    if data.get("verificationState") is not None:
        import capo_iot.types.verification_state

        out["verification_state"] = capo_iot.types.verification_state._deserialize_json(
            data["verificationState"]
        )
    if data.get("verificationStateDescription") is not None:
        out["verification_state_description"] = data["verificationStateDescription"]
    if data.get("violationEventTime") is not None:
        import capo_iot.types.timestamp

        out["violation_event_time"] = capo_iot.types.timestamp._deserialize_json(
            data["violationEventTime"]
        )
    return out
