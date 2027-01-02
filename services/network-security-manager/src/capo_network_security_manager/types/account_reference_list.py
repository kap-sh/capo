"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#AccountReferenceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.account_reference

AccountReferenceList: TypeAlias = list[
    "capo_network_security_manager.types.account_reference.AccountReference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountReferenceList:
    import capo_network_security_manager.types.account_reference

    out: AccountReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.account_reference._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AccountReferenceList) -> list[Any]:
    import capo_network_security_manager.types.account_reference

    return [
        capo_network_security_manager.types.account_reference._redact_sensitive(item)
        for item in value
    ]
