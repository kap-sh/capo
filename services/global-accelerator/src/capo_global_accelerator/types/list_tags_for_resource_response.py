"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_global_accelerator.types.tags.Tags"]
    """<p>Root level tag for the Tags parameters.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_global_accelerator.types.tags

        out["tags"] = capo_global_accelerator.types.tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
