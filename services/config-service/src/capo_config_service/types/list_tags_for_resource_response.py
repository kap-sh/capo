"""Generated from Smithy shape ``com.amazonaws.configservice#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.next_token
    import capo_config_service.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_config_service.types.tag_list.TagList"]
    """<p>The tags for the resource.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_config_service.types.tag_list

        out["tags"] = capo_config_service.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
