"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ListAssociatedAttributeGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group_ids
    import capo_service_catalog_appregistry.types.next_token


class ListAssociatedAttributeGroupsResponse(TypedDict, closed=True):
    attribute_groups: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group_ids.AttributeGroupIds"
    ]
    """<p>A list of attribute group IDs.</p>"""
    next_token: NotRequired[
        "capo_service_catalog_appregistry.types.next_token.NextToken"
    ]
    """<p>The token to use to get the next page of results after a previous API call. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssociatedAttributeGroupsResponse:
    out: ListAssociatedAttributeGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributeGroups") is not None:
        import capo_service_catalog_appregistry.types.attribute_group_ids

        out["attribute_groups"] = (
            capo_service_catalog_appregistry.types.attribute_group_ids._deserialize_json(
                data["attributeGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
