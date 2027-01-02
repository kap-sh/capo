"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UntagOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_arn_v2
    import capo_resource_groups.types.tag_key_list


class UntagOutput(TypedDict, closed=True):
    arn: NotRequired["capo_resource_groups.types.group_arn_v2.GroupArnV2"]
    """<p>The Amazon resource name (ARN) of the resource group from which tags have been removed.</p>"""
    keys: NotRequired["capo_resource_groups.types.tag_key_list.TagKeyList"]
    """<p>The keys of the tags that were removed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UntagOutput:
    out: UntagOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Keys") is not None:
        import capo_resource_groups.types.tag_key_list

        out["keys"] = capo_resource_groups.types.tag_key_list._deserialize_json(
            data["Keys"]
        )
    return out
