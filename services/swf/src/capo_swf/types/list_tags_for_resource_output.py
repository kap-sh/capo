"""Generated from Smithy shape ``com.amazonaws.swf#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_swf.types.resource_tag_list


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_swf.types.resource_tag_list.ResourceTagList"]
    """<p>An array of tags associated with the domain.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_swf.types.resource_tag_list

        out["tags"] = capo_swf.types.resource_tag_list._deserialize_aws_json_1_0(
            data["tags"]
        )
    return out
