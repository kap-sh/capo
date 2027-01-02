"""Generated from Smithy shape ``com.amazonaws.costexplorer#UpdateCostAllocationTagsStatusError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.error_message
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.tag_key


class UpdateCostAllocationTagsStatusError(TypedDict, closed=True):
    tag_key: NotRequired["capo_cost_explorer.types.tag_key.TagKey"]
    """<p>The key for the cost allocation tag. </p>"""
    code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>An error code representing why the action failed on this entry. </p>"""
    message: NotRequired["capo_cost_explorer.types.error_message.ErrorMessage"]
    """<p>A message explaining why the action failed on this entry. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateCostAllocationTagsStatusError:
    out: UpdateCostAllocationTagsStatusError = {}  # type: ignore[typeddict-item]
    if data.get("TagKey") is not None:
        out["tag_key"] = data["TagKey"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
