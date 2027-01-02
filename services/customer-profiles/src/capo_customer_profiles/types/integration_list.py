"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntegrationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_integration_item

IntegrationList: TypeAlias = list[
    "capo_customer_profiles.types.list_integration_item.ListIntegrationItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationList:
    import capo_customer_profiles.types.list_integration_item

    out: IntegrationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.list_integration_item._deserialize_json(item)
        )
    return out
