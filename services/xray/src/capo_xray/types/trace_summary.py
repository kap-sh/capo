"""Generated from Smithy shape ``com.amazonaws.xray#TraceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.annotations
    import capo_xray.types.error_root_causes
    import capo_xray.types.fault_root_causes
    import capo_xray.types.http
    import capo_xray.types.integer
    import capo_xray.types.nullable_boolean
    import capo_xray.types.nullable_double
    import capo_xray.types.response_time_root_causes
    import capo_xray.types.service_id
    import capo_xray.types.service_ids
    import capo_xray.types.timestamp
    import capo_xray.types.trace_availability_zones
    import capo_xray.types.trace_id
    import capo_xray.types.trace_instance_ids
    import capo_xray.types.trace_resource_ar_ns
    import capo_xray.types.trace_users


class TraceSummary(TypedDict, closed=True):
    id: NotRequired["capo_xray.types.trace_id.TraceId"]
    """<p>The unique identifier for the request that generated the trace's segments and subsegments.</p>"""
    start_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The start time of a trace, based on the earliest trace segment start time.</p>"""
    duration: NotRequired["capo_xray.types.nullable_double.NullableDouble"]
    """<p> The length of time in seconds between the start time of the earliest segment that started and the end time of the last segment that completed.</p>"""
    response_time: NotRequired["capo_xray.types.nullable_double.NullableDouble"]
    """<p>The length of time in seconds between the start and end times of the root segment. If the service performs work asynchronously, the response time measures the time before the response is sent to the user, while the duration measures the amount of time before the last traced activity completes.</p>"""
    has_fault: NotRequired["capo_xray.types.nullable_boolean.NullableBoolean"]
    """<p>The root segment document has a 500 series error.</p>"""
    has_error: NotRequired["capo_xray.types.nullable_boolean.NullableBoolean"]
    """<p>The root segment document has a 400 series error.</p>"""
    has_throttle: NotRequired["capo_xray.types.nullable_boolean.NullableBoolean"]
    """<p>One or more of the segment documents has a 429 throttling error.</p>"""
    is_partial: NotRequired["capo_xray.types.nullable_boolean.NullableBoolean"]
    """<p>One or more of the segment documents is in progress.</p>"""
    http: NotRequired["capo_xray.types.http.Http"]
    """<p>Information about the HTTP request served by the trace.</p>"""
    annotations: NotRequired["capo_xray.types.annotations.Annotations"]
    """<p>Annotations from the trace's segment documents.</p>"""
    users: NotRequired["capo_xray.types.trace_users.TraceUsers"]
    """<p>Users from the trace's segment documents.</p>"""
    service_ids: NotRequired["capo_xray.types.service_ids.ServiceIds"]
    """<p>Service IDs from the trace's segment documents.</p>"""
    resource_ar_ns: NotRequired[
        "capo_xray.types.trace_resource_ar_ns.TraceResourceARNs"
    ]
    """<p>A list of resource ARNs for any resource corresponding to the trace segments.</p>"""
    instance_ids: NotRequired["capo_xray.types.trace_instance_ids.TraceInstanceIds"]
    """<p>A list of EC2 instance IDs for any instance corresponding to the trace segments.</p>"""
    availability_zones: NotRequired[
        "capo_xray.types.trace_availability_zones.TraceAvailabilityZones"
    ]
    """<p>A list of Availability Zones for any zone corresponding to the trace segments.</p>"""
    entry_point: NotRequired["capo_xray.types.service_id.ServiceId"]
    """<p>The root of a trace.</p>"""
    fault_root_causes: NotRequired["capo_xray.types.fault_root_causes.FaultRootCauses"]
    """<p>A collection of FaultRootCause structures corresponding to the trace segments.</p>"""
    error_root_causes: NotRequired["capo_xray.types.error_root_causes.ErrorRootCauses"]
    """<p>A collection of ErrorRootCause structures corresponding to the trace segments.</p>"""
    response_time_root_causes: NotRequired[
        "capo_xray.types.response_time_root_causes.ResponseTimeRootCauses"
    ]
    """<p>A collection of ResponseTimeRootCause structures corresponding to the trace segments.</p>"""
    revision: "capo_xray.types.integer.Integer"
    """<p>The revision number of a trace.</p>"""
    matched_event_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The matched time stamp of a defined event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TraceSummary:
    out: TraceSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("StartTime") is not None:
        import capo_xray.types.timestamp

        out["start_time"] = capo_xray.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("Duration") is not None:
        out["duration"] = float(data["Duration"])
    if data.get("ResponseTime") is not None:
        out["response_time"] = float(data["ResponseTime"])
    if data.get("HasFault") is not None:
        out["has_fault"] = data["HasFault"]
    if data.get("HasError") is not None:
        out["has_error"] = data["HasError"]
    if data.get("HasThrottle") is not None:
        out["has_throttle"] = data["HasThrottle"]
    if data.get("IsPartial") is not None:
        out["is_partial"] = data["IsPartial"]
    if data.get("Http") is not None:
        import capo_xray.types.http

        out["http"] = capo_xray.types.http._deserialize_json(data["Http"])
    if data.get("Annotations") is not None:
        import capo_xray.types.annotations

        out["annotations"] = capo_xray.types.annotations._deserialize_json(
            data["Annotations"]
        )
    if data.get("Users") is not None:
        import capo_xray.types.trace_users

        out["users"] = capo_xray.types.trace_users._deserialize_json(data["Users"])
    if data.get("ServiceIds") is not None:
        import capo_xray.types.service_ids

        out["service_ids"] = capo_xray.types.service_ids._deserialize_json(
            data["ServiceIds"]
        )
    if data.get("ResourceARNs") is not None:
        import capo_xray.types.trace_resource_ar_ns

        out["resource_ar_ns"] = capo_xray.types.trace_resource_ar_ns._deserialize_json(
            data["ResourceARNs"]
        )
    if data.get("InstanceIds") is not None:
        import capo_xray.types.trace_instance_ids

        out["instance_ids"] = capo_xray.types.trace_instance_ids._deserialize_json(
            data["InstanceIds"]
        )
    if data.get("AvailabilityZones") is not None:
        import capo_xray.types.trace_availability_zones

        out["availability_zones"] = (
            capo_xray.types.trace_availability_zones._deserialize_json(
                data["AvailabilityZones"]
            )
        )
    if data.get("EntryPoint") is not None:
        import capo_xray.types.service_id

        out["entry_point"] = capo_xray.types.service_id._deserialize_json(
            data["EntryPoint"]
        )
    if data.get("FaultRootCauses") is not None:
        import capo_xray.types.fault_root_causes

        out["fault_root_causes"] = capo_xray.types.fault_root_causes._deserialize_json(
            data["FaultRootCauses"]
        )
    if data.get("ErrorRootCauses") is not None:
        import capo_xray.types.error_root_causes

        out["error_root_causes"] = capo_xray.types.error_root_causes._deserialize_json(
            data["ErrorRootCauses"]
        )
    if data.get("ResponseTimeRootCauses") is not None:
        import capo_xray.types.response_time_root_causes

        out["response_time_root_causes"] = (
            capo_xray.types.response_time_root_causes._deserialize_json(
                data["ResponseTimeRootCauses"]
            )
        )
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    else:
        out["revision"] = 0
    if data.get("MatchedEventTime") is not None:
        import capo_xray.types.timestamp

        out["matched_event_time"] = capo_xray.types.timestamp._deserialize_json(
            data["MatchedEventTime"]
        )
    return out
