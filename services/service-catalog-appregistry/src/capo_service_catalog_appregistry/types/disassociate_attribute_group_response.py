"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#DisassociateAttributeGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_arn
    import capo_service_catalog_appregistry.types.attribute_group_arn


class DisassociateAttributeGroupResponse(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_service_catalog_appregistry.types.application_arn.ApplicationArn"
    ]
    """<p>The Amazon resource name (ARN) that specifies the application.</p>"""
    attribute_group_arn: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group_arn.AttributeGroupArn"
    ]
    """<p>The Amazon resource name (ARN) that specifies the attribute group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateAttributeGroupResponse:
    out: DisassociateAttributeGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationArn") is not None:
        out["application_arn"] = data["applicationArn"]
    if data.get("attributeGroupArn") is not None:
        out["attribute_group_arn"] = data["attributeGroupArn"]
    return out
