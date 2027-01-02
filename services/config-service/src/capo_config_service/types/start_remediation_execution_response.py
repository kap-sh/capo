"""Generated from Smithy shape ``com.amazonaws.configservice#StartRemediationExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.resource_keys
    import capo_config_service.types.string


class StartRemediationExecutionResponse(TypedDict, closed=True):
    failure_message: NotRequired["capo_config_service.types.string.String"]
    """<p>Returns a failure message. For example, the resource is already compliant.</p>"""
    failed_items: NotRequired["capo_config_service.types.resource_keys.ResourceKeys"]
    """<p>For resources that have failed to start execution, the API returns a resource key object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartRemediationExecutionResponse:
    out: StartRemediationExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("FailedItems") is not None:
        import capo_config_service.types.resource_keys

        out["failed_items"] = (
            capo_config_service.types.resource_keys._deserialize_aws_json_1_1(
                data["FailedItems"]
            )
        )
    return out
