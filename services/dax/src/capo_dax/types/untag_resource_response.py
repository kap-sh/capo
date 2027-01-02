"""Generated from Smithy shape ``com.amazonaws.dax#UntagResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.tag_list


class UntagResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_dax.types.tag_list.TagList"]
    """<p>The tag keys that have been removed from the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UntagResourceResponse:
    out: UntagResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_dax.types.tag_list

        out["tags"] = capo_dax.types.tag_list._deserialize_aws_json_1_1(data["Tags"])
    return out
