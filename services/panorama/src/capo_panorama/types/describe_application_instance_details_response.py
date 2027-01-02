"""Generated from Smithy shape ``com.amazonaws.panorama#DescribeApplicationInstanceDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.application_instance_id
    import capo_panorama.types.application_instance_name
    import capo_panorama.types.default_runtime_context_device
    import capo_panorama.types.description
    import capo_panorama.types.manifest_overrides_payload
    import capo_panorama.types.manifest_payload
    import capo_panorama.types.time_stamp


class DescribeApplicationInstanceDetailsResponse(TypedDict, closed=True):
    name: NotRequired[
        "capo_panorama.types.application_instance_name.ApplicationInstanceName"
    ]
    """<p>The application instance's name.</p>"""
    description: NotRequired["capo_panorama.types.description.Description"]
    """<p>The application instance's description.</p>"""
    default_runtime_context_device: NotRequired[
        "capo_panorama.types.default_runtime_context_device.DefaultRuntimeContextDevice"
    ]
    """<p>The application instance's default runtime context device.</p>"""
    manifest_payload: NotRequired[
        "capo_panorama.types.manifest_payload.ManifestPayload"
    ]
    """<p>The application instance's configuration manifest.</p>"""
    manifest_overrides_payload: NotRequired[
        "capo_panorama.types.manifest_overrides_payload.ManifestOverridesPayload"
    ]
    """<p>Parameter overrides for the configuration manifest.</p>"""
    application_instance_id_to_replace: NotRequired[
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    ]
    """<p>The ID of the application instance that this instance replaced.</p>"""
    created_time: NotRequired["capo_panorama.types.time_stamp.TimeStamp"]
    """<p>When the application instance was created.</p>"""
    application_instance_id: NotRequired[
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    ]
    """<p>The application instance's ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeApplicationInstanceDetailsResponse:
    out: DescribeApplicationInstanceDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DefaultRuntimeContextDevice") is not None:
        out["default_runtime_context_device"] = data["DefaultRuntimeContextDevice"]
    if data.get("ManifestPayload") is not None:
        import capo_panorama.types.manifest_payload

        out["manifest_payload"] = (
            capo_panorama.types.manifest_payload._deserialize_json(
                data["ManifestPayload"]
            )
        )
    if data.get("ManifestOverridesPayload") is not None:
        import capo_panorama.types.manifest_overrides_payload

        out["manifest_overrides_payload"] = (
            capo_panorama.types.manifest_overrides_payload._deserialize_json(
                data["ManifestOverridesPayload"]
            )
        )
    if data.get("ApplicationInstanceIdToReplace") is not None:
        out["application_instance_id_to_replace"] = data[
            "ApplicationInstanceIdToReplace"
        ]
    if data.get("CreatedTime") is not None:
        import capo_panorama.types.time_stamp

        out["created_time"] = capo_panorama.types.time_stamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("ApplicationInstanceId") is not None:
        out["application_instance_id"] = data["ApplicationInstanceId"]
    return out
