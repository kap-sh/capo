"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#AttributeGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attribute_group_summary

AttributeGroupSummaries: TypeAlias = list[
    "capo_service_catalog_appregistry.types.attribute_group_summary.AttributeGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributeGroupSummaries:
    import capo_service_catalog_appregistry.types.attribute_group_summary

    out: AttributeGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog_appregistry.types.attribute_group_summary._deserialize_json(
                item
            )
        )
    return out
