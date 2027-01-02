"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_application_auto_scaling.types.tag_map.TagMap"]
    """<p>A list of tags. Each tag consists of a tag key and a tag value.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_application_auto_scaling.types.tag_map

        out["tags"] = (
            capo_application_auto_scaling.types.tag_map._deserialize_aws_json_1_1(
                data["Tags"]
            )
        )
    return out
