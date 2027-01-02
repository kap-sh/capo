"""Generated from Smithy shape ``com.amazonaws.servicequotas#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.output_tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_service_quotas.types.output_tags.OutputTags"]
    """<p>A complex data type that contains zero or more tag elements.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_service_quotas.types.output_tags

        out["tags"] = capo_service_quotas.types.output_tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
