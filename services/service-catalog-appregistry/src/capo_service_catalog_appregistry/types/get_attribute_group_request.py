"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#GetAttributeGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group_specifier


class GetAttributeGroupRequest(TypedDict, closed=True):
    attribute_group: "capo_service_catalog_appregistry.types.attribute_group_specifier.AttributeGroupSpecifier"
    """<p> The name, ID, or ARN of the attribute group that holds the attributes to describe the application. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAttributeGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAttributeGroupRequest:
    out: GetAttributeGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("attributeGroup") is not None:
        out["attribute_group"] = data["attributeGroup"]
    else:
        out["attribute_group"] = ""
    return out
