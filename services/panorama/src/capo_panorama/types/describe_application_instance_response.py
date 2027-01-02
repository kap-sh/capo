"""Generated from Smithy shape ``com.amazonaws.panorama#DescribeApplicationInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.application_instance_arn
    import capo_panorama.types.application_instance_health_status
    import capo_panorama.types.application_instance_id
    import capo_panorama.types.application_instance_name
    import capo_panorama.types.application_instance_status
    import capo_panorama.types.application_instance_status_description
    import capo_panorama.types.default_runtime_context_device
    import capo_panorama.types.description
    import capo_panorama.types.device_name
    import capo_panorama.types.reported_runtime_context_states
    import capo_panorama.types.runtime_role_arn
    import capo_panorama.types.tag_map
    import capo_panorama.types.time_stamp


class DescribeApplicationInstanceResponse(TypedDict, closed=True):
    name: NotRequired[
        "capo_panorama.types.application_instance_name.ApplicationInstanceName"
    ]
    """<p>The application instance's name.</p>"""
    description: NotRequired["capo_panorama.types.description.Description"]
    """<p>The application instance's description.</p>"""
    default_runtime_context_device: NotRequired[
        "capo_panorama.types.default_runtime_context_device.DefaultRuntimeContextDevice"
    ]
    """<p>The device's ID.</p>"""
    default_runtime_context_device_name: NotRequired[
        "capo_panorama.types.device_name.DeviceName"
    ]
    """<p>The device's bane.</p>"""
    application_instance_id_to_replace: NotRequired[
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    ]
    """<p>The ID of the application instance that this instance replaced.</p>"""
    runtime_role_arn: NotRequired["capo_panorama.types.runtime_role_arn.RuntimeRoleArn"]
    """<p>The application instance's runtime role ARN.</p>"""
    status: NotRequired[
        "capo_panorama.types.application_instance_status.ApplicationInstanceStatus"
    ]
    """<p>The application instance's status.</p>"""
    health_status: NotRequired[
        "capo_panorama.types.application_instance_health_status.ApplicationInstanceHealthStatus"
    ]
    """<p>The application instance's health status.</p>"""
    status_description: NotRequired[
        "capo_panorama.types.application_instance_status_description.ApplicationInstanceStatusDescription"
    ]
    """<p>The application instance's status description.</p>"""
    created_time: NotRequired["capo_panorama.types.time_stamp.TimeStamp"]
    """<p>When the application instance was created.</p>"""
    last_updated_time: NotRequired["capo_panorama.types.time_stamp.TimeStamp"]
    """<p>The application instance was updated.</p>"""
    application_instance_id: NotRequired[
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    ]
    """<p>The application instance's ID.</p>"""
    arn: NotRequired[
        "capo_panorama.types.application_instance_arn.ApplicationInstanceArn"
    ]
    """<p>The application instance's ARN.</p>"""
    tags: NotRequired["capo_panorama.types.tag_map.TagMap"]
    """<p>The application instance's tags.</p>"""
    runtime_context_states: NotRequired[
        "capo_panorama.types.reported_runtime_context_states.ReportedRuntimeContextStates"
    ]
    """<p>The application instance's state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeApplicationInstanceResponse:
    out: DescribeApplicationInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DefaultRuntimeContextDevice") is not None:
        out["default_runtime_context_device"] = data["DefaultRuntimeContextDevice"]
    if data.get("DefaultRuntimeContextDeviceName") is not None:
        out["default_runtime_context_device_name"] = data[
            "DefaultRuntimeContextDeviceName"
        ]
    if data.get("ApplicationInstanceIdToReplace") is not None:
        out["application_instance_id_to_replace"] = data[
            "ApplicationInstanceIdToReplace"
        ]
    if data.get("RuntimeRoleArn") is not None:
        out["runtime_role_arn"] = data["RuntimeRoleArn"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("HealthStatus") is not None:
        out["health_status"] = data["HealthStatus"]
    if data.get("StatusDescription") is not None:
        out["status_description"] = data["StatusDescription"]
    if data.get("CreatedTime") is not None:
        import capo_panorama.types.time_stamp

        out["created_time"] = capo_panorama.types.time_stamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_panorama.types.time_stamp

        out["last_updated_time"] = capo_panorama.types.time_stamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    if data.get("ApplicationInstanceId") is not None:
        out["application_instance_id"] = data["ApplicationInstanceId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Tags") is not None:
        import capo_panorama.types.tag_map

        out["tags"] = capo_panorama.types.tag_map._deserialize_json(data["Tags"])
    if data.get("RuntimeContextStates") is not None:
        import capo_panorama.types.reported_runtime_context_states

        out["runtime_context_states"] = (
            capo_panorama.types.reported_runtime_context_states._deserialize_json(
                data["RuntimeContextStates"]
            )
        )
    return out
