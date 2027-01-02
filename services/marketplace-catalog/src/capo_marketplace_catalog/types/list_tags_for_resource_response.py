"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resource_arn
    import capo_marketplace_catalog.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    resource_arn: NotRequired["capo_marketplace_catalog.types.resource_arn.ResourceARN"]
    """<p>Required. The ARN associated with the resource you want to list tags on.</p>"""
    tags: NotRequired["capo_marketplace_catalog.types.tag_list.TagList"]
    """<p>Required. A list of objects specifying each key name and value. Number of objects allowed: 1-50.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Tags") is not None:
        import capo_marketplace_catalog.types.tag_list

        out["tags"] = capo_marketplace_catalog.types.tag_list._deserialize_json(
            data["Tags"]
        )
    return out
