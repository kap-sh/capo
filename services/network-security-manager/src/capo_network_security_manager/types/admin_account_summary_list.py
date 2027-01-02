"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#AdminAccountSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.admin_account_summary

AdminAccountSummaryList: TypeAlias = list[
    "capo_network_security_manager.types.admin_account_summary.AdminAccountSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdminAccountSummaryList:
    import capo_network_security_manager.types.admin_account_summary

    out: AdminAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.admin_account_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AdminAccountSummaryList) -> list[Any]:
    import capo_network_security_manager.types.admin_account_summary

    return [
        capo_network_security_manager.types.admin_account_summary._redact_sensitive(
            item
        )
        for item in value
    ]
