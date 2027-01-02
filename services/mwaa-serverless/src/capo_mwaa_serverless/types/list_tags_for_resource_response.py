"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_mwaa_serverless.types.tags.Tags"]
    """<p>A map of tags that are associated with the resource, where each tag consists of a key-value pair.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_mwaa_serverless.types.tags

        out["tags"] = capo_mwaa_serverless.types.tags._deserialize_aws_json_1_0(
            data["Tags"]
        )
    return out
