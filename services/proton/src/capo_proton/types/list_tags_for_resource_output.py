"""Generated from Smithy shape ``com.amazonaws.proton#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.tag_list


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: "capo_proton.types.tag_list.TagList"
    """<p>A list of resource tags with detail data.</p>"""
    next_token: NotRequired["str"]
    """<p>A token that indicates the location of the next resource tag in the array of resource tags, after the current requested list of resource tags.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_proton.types.tag_list

        out["tags"] = capo_proton.types.tag_list._deserialize_aws_json_1_0(data["tags"])
    else:
        out["tags"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
