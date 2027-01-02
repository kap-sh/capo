"""Generated from Smithy shape ``com.amazonaws.guardduty#AccountDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.account_detail

AccountDetails: TypeAlias = list["capo_guardduty.types.account_detail.AccountDetail"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountDetails) -> list:
    import capo_guardduty.types.account_detail

    out: list = []
    for item in value:
        out.append(capo_guardduty.types.account_detail._serialize_json(item))
    return out


def _redact_sensitive(value: AccountDetails) -> list[Any]:
    import capo_guardduty.types.account_detail

    return [
        capo_guardduty.types.account_detail._redact_sensitive(item) for item in value
    ]
