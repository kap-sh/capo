"""Generated from Smithy shape ``com.amazonaws.budgets#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.resource_tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    resource_tags: NotRequired["capo_budgets.types.resource_tag_list.ResourceTagList"]
    """<p>The tags associated with the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceTags") is not None:
        import capo_budgets.types.resource_tag_list

        out["resource_tags"] = (
            capo_budgets.types.resource_tag_list._deserialize_aws_json_1_1(
                data["ResourceTags"]
            )
        )
    return out
