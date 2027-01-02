"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.resource_tag_list
    import capo_cloudtrail.types.string


class ListTagsResponse(TypedDict, closed=True):
    resource_tag_list: NotRequired[
        "capo_cloudtrail.types.resource_tag_list.ResourceTagList"
    ]
    """<p>A list of resource tags.</p>"""
    next_token: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>Reserved for future use.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsResponse:
    out: ListTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceTagList") is not None:
        import capo_cloudtrail.types.resource_tag_list

        out["resource_tag_list"] = (
            capo_cloudtrail.types.resource_tag_list._deserialize_aws_json_1_1(
                data["ResourceTagList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
