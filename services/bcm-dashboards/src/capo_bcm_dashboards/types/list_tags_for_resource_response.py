"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.resource_tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    resource_tags: NotRequired[
        "capo_bcm_dashboards.types.resource_tag_list.ResourceTagList"
    ]
    """<p>The list of tags associated with the specified dashboard resource.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceTags") is not None:
        import capo_bcm_dashboards.types.resource_tag_list

        out["resource_tags"] = (
            capo_bcm_dashboards.types.resource_tag_list._deserialize_aws_json_1_0(
                data["resourceTags"]
            )
        )
    return out
