"""Generated from Smithy shape ``com.amazonaws.glue#GetTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.tags_map


class GetTagsResponse(TypedDict, closed=True):
    tags: NotRequired["capo_glue.types.tags_map.TagsMap"]
    """<p>The requested tags.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTagsResponse:
    out: GetTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_glue.types.tags_map

        out["tags"] = capo_glue.types.tags_map._deserialize_aws_json_1_1(data["Tags"])
    return out
