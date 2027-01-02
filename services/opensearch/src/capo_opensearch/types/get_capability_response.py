"""Generated from Smithy shape ``com.amazonaws.opensearch#GetCapabilityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.application_id
    import capo_opensearch.types.capability_extended_response_config
    import capo_opensearch.types.capability_failures
    import capo_opensearch.types.capability_name
    import capo_opensearch.types.capability_status


class GetCapabilityResponse(TypedDict, closed=True):
    capability_name: NotRequired["capo_opensearch.types.capability_name.CapabilityName"]
    """<p>The name of the capability.</p>"""
    application_id: NotRequired["capo_opensearch.types.application_id.ApplicationId"]
    """<p>The unique identifier of the OpenSearch UI application.</p>"""
    status: NotRequired["capo_opensearch.types.capability_status.CapabilityStatus"]
    """<p>The current status of the capability. Possible values: <code>creating</code>, <code>create_failed</code>, <code>active</code>, <code>updating</code>, <code>update_failed</code>, <code>deleting</code>, <code>delete_failed</code>.</p>"""
    capability_config: NotRequired[
        "capo_opensearch.types.capability_extended_response_config.CapabilityExtendedResponseConfig"
    ]
    """<p>The configuration settings for the capability, including capability-specific settings such as AI configuration.</p>"""
    failures: NotRequired[
        "capo_opensearch.types.capability_failures.CapabilityFailures"
    ]
    """<p>A list of failures associated with the capability, if any. Each failure includes a reason and details about what went wrong.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCapabilityResponse:
    out: GetCapabilityResponse = {}  # type: ignore[typeddict-item]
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
        import capo_opensearch.types.capability_extended_response_config

        out["capability_config"] = (
            capo_opensearch.types.capability_extended_response_config._deserialize_json(
                data["capabilityConfig"]
            )
        )
    if data.get("failures") is not None:
        import capo_opensearch.types.capability_failures

        out["failures"] = capo_opensearch.types.capability_failures._deserialize_json(
            data["failures"]
        )
    return out
