"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_iotsecuretunneling.types.tag_list.TagList"]
    """<p>The tags for the specified resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_iotsecuretunneling.types.tag_list

        out["tags"] = capo_iotsecuretunneling.types.tag_list._deserialize_aws_json_1_1(
            data["tags"]
        )
    return out
