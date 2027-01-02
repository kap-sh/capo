"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#CreateAttributeGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group


class CreateAttributeGroupResponse(TypedDict, closed=True):
    attribute_group: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group.AttributeGroup"
    ]
    """<p>Information about the attribute group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAttributeGroupResponse:
    out: CreateAttributeGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributeGroup") is not None:
        import capo_service_catalog_appregistry.types.attribute_group

        out["attribute_group"] = (
            capo_service_catalog_appregistry.types.attribute_group._deserialize_json(
                data["attributeGroup"]
            )
        )
    return out
