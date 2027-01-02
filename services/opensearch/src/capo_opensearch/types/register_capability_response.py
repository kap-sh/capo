"""Generated from Smithy shape ``com.amazonaws.opensearch#RegisterCapabilityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.application_id
    import capo_opensearch.types.capability_base_response_config
    import capo_opensearch.types.capability_name
    import capo_opensearch.types.capability_status


class RegisterCapabilityResponse(TypedDict, closed=True):
    capability_name: NotRequired["capo_opensearch.types.capability_name.CapabilityName"]
    """<p>The name of the registered capability.</p>"""
    application_id: NotRequired["capo_opensearch.types.application_id.ApplicationId"]
    """<p>The unique identifier of the OpenSearch UI application.</p>"""
    status: NotRequired["capo_opensearch.types.capability_status.CapabilityStatus"]
    """<p>The current status of the capability. Possible values: <code>creating</code>, <code>create_failed</code>, <code>active</code>, <code>updating</code>, <code>update_failed</code>, <code>deleting</code>, <code>delete_failed</code>.</p>"""
    capability_config: NotRequired[
        "capo_opensearch.types.capability_base_response_config.CapabilityBaseResponseConfig"
    ]
    """<p>The configuration settings for the registered capability.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterCapabilityResponse:
    out: RegisterCapabilityResponse = {}  # type: ignore[typeddict-item]
    if data.get("capabilityName") is not None:
        out["capability_name"] = data["capabilityName"]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("status") is not None:
        import capo_opensearch.types.capability_status

        out["status"] = capo_opensearch.types.capability_status._deserialize_json(
            data["status"]
        )
    if data.get("capabilityConfig") is not None:
        import capo_opensearch.types.capability_base_response_config

        out["capability_config"] = (
            capo_opensearch.types.capability_base_response_config._deserialize_json(
                data["capabilityConfig"]
            )
        )
    return out
