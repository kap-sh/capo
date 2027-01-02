"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.next_page_token
    import capo_bcm_data_exports.types.resource_tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    resource_tags: NotRequired[
        "capo_bcm_data_exports.types.resource_tag_list.ResourceTagList"
    ]
    """<p>An optional list of tags to associate with the specified export. Each tag consists of a key and a value, and each key must be unique for the resource.</p>"""
    next_token: NotRequired["capo_bcm_data_exports.types.next_page_token.NextPageToken"]
    """<p>The token to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceTags") is not None:
        import capo_bcm_data_exports.types.resource_tag_list

        out["resource_tags"] = (
            capo_bcm_data_exports.types.resource_tag_list._deserialize_aws_json_1_1(
                data["ResourceTags"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
