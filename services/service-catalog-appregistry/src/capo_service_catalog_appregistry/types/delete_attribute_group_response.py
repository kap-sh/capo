"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#DeleteAttributeGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group_summary


class DeleteAttributeGroupResponse(TypedDict, closed=True):
    attribute_group: NotRequired[
        "capo_service_catalog_appregistry.types.attribute_group_summary.AttributeGroupSummary"
    ]
    """<p>Information about the deleted attribute group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteAttributeGroupResponse:
    out: DeleteAttributeGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributeGroup") is not None:
        import capo_service_catalog_appregistry.types.attribute_group_summary

        out["attribute_group"] = (
            capo_service_catalog_appregistry.types.attribute_group_summary._deserialize_json(
                data["attributeGroup"]
            )
        )
    return out
