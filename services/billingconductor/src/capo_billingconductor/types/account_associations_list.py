"""Generated from Smithy shape ``com.amazonaws.billingconductor#AccountAssociationsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.account_associations_list_element

AccountAssociationsList: TypeAlias = list[
    "capo_billingconductor.types.account_associations_list_element.AccountAssociationsListElement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountAssociationsList:
    import capo_billingconductor.types.account_associations_list_element

    out: AccountAssociationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billingconductor.types.account_associations_list_element._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AccountAssociationsList) -> list[Any]:
    import capo_billingconductor.types.account_associations_list_element

    return [
        capo_billingconductor.types.account_associations_list_element._redact_sensitive(
            item
        )
        for item in value
    ]
