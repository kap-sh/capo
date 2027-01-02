"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ListAttributeGroupsForApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group_details_list
    import capo_service_catalog_appregistry.types.next_token


class ListAttributeGroupsForApplicationResponse(TypedDict, closed=True):
    attribute_groups_details: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group_details_list.AttributeGroupDetailsList"
    ]
    """<p> The details related to a specific attribute group. </p>"""
    next_token: NotRequired[
        "capo_service_catalog_appregistry.types.next_token.NextToken"
    ]
    """<p>The token to use to get the next page of results after a previous API call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAttributeGroupsForApplicationResponse:
    out: ListAttributeGroupsForApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributeGroupsDetails") is not None:
        import capo_service_catalog_appregistry.types.attribute_group_details_list

        out["attribute_groups_details"] = (
            capo_service_catalog_appregistry.types.attribute_group_details_list._deserialize_json(
                data["attributeGroupsDetails"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
