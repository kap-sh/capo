"""Generated from Smithy shape ``com.amazonaws.pcs#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.response_tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_pcs.types.response_tag_map.ResponseTagMap"]
    """<p>1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and can be an empty string.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_pcs.types.response_tag_map

        out["tags"] = capo_pcs.types.response_tag_map._deserialize_aws_json_1_0(
            data["tags"]
        )
    return out
