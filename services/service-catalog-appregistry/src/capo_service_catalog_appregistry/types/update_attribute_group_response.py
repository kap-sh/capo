"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#UpdateAttributeGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group


class UpdateAttributeGroupResponse(TypedDict, closed=True):
    attribute_group: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group.AttributeGroup"
    ]
    """<p>The updated information of the attribute group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAttributeGroupResponse:
    out: UpdateAttributeGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributeGroup") is not None:
        import capo_service_catalog_appregistry.types.attribute_group

        out["attribute_group"] = (
            capo_service_catalog_appregistry.types.attribute_group._deserialize_json(
                data["attributeGroup"]
            )
        )
    return out
