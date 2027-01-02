"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#AccountAssociationListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.account_association_item

AccountAssociationListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.account_association_item.AccountAssociationItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountAssociationListDefinition:
    import capo_iot_managed_integrations.types.account_association_item

    out: AccountAssociationListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.account_association_item._deserialize_json(
                item
            )
        )
    return out
