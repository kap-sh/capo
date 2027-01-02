"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_partnercentral_benefits.types.tags.Tags"]
    """<p>A list of key-value pairs representing the tags associated with the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_partnercentral_benefits.types.tags

        out["tags"] = capo_partnercentral_benefits.types.tags._deserialize_aws_json_1_0(
            data["tags"]
        )
    return out
