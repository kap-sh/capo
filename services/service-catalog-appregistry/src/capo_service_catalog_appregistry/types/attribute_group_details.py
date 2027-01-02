"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#AttributeGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group_arn
    import capo_service_catalog_appregistry.types.attribute_group_id
    import capo_service_catalog_appregistry.types.created_by
    import capo_service_catalog_appregistry.types.name


class AttributeGroupDetails(TypedDict, closed=True):
    id: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group_id.AttributeGroupId"
    ]
    """<p>The unique identifier of the attribute group.</p>"""
    arn: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group_arn.AttributeGroupArn"
    ]
    """<p>The Amazon resource name (ARN) that specifies the attribute group.</p>"""
    name: NotRequired["capo_service_catalog_appregistry.types.name.Name"]
    """<important> <p> This field is no longer supported. We recommend you don't use the field when using <code>ListAttributeGroupsForApplication</code>. </p> </important> <p> The name of the attribute group. </p>"""
    created_by: NotRequired[
        "capo_service_catalog_appregistry.types.created_by.CreatedBy"
    ]
    """<p>The service principal that created the attribute group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttributeGroupDetails:
    out: AttributeGroupDetails = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    return out
