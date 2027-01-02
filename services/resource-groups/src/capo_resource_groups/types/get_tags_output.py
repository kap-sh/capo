"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GetTagsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_arn_v2
    import capo_resource_groups.types.tags


class GetTagsOutput(TypedDict, closed=True):
    arn: NotRequired["capo_resource_groups.types.group_arn_v2.GroupArnV2"]
    """<p>TheAmazon resource name (ARN) of the tagged resource group.</p>"""
    tags: NotRequired["capo_resource_groups.types.tags.Tags"]
    """<p>The tags associated with the specified resource group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTagsOutput:
    out: GetTagsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Tags") is not None:
        import capo_resource_groups.types.tags

        out["tags"] = capo_resource_groups.types.tags._deserialize_json(data["Tags"])
    return out
