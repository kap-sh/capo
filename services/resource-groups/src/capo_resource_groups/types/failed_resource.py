"""Generated from Smithy shape ``com.amazonaws.resourcegroups#FailedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.error_code
    import capo_resource_groups.types.error_message
    import capo_resource_groups.types.resource_arn


class FailedResource(TypedDict, closed=True):
    resource_arn: NotRequired["capo_resource_groups.types.resource_arn.ResourceArn"]
    """<p>The Amazon resource name (ARN) of the resource that failed to be added or removed.</p>"""
    error_message: NotRequired["capo_resource_groups.types.error_message.ErrorMessage"]
    """<p>The error message text associated with the failure.</p>"""
    error_code: NotRequired["capo_resource_groups.types.error_code.ErrorCode"]
    """<p>The error code associated with the failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedResource:
    out: FailedResource = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    return out
