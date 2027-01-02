"""Generated from Smithy shape ``com.amazonaws.accountaccess#ApplicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_account_access.types.application_summary

ApplicationList: TypeAlias = list[
    "capo_account_access.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationList:
    import capo_account_access.types.application_summary

    out: ApplicationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_account_access.types.application_summary._deserialize_json(item)
        )
    return out
