"""Generated from Smithy shape ``com.amazonaws.detective#AccountList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.account

AccountList: TypeAlias = list["capo_detective.types.account.Account"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountList) -> list:
    import capo_detective.types.account

    out: list = []
    for item in value:
        out.append(capo_detective.types.account._serialize_json(item))
    return out


def _redact_sensitive(value: AccountList) -> list[Any]:
    import capo_detective.types.account

    return [capo_detective.types.account._redact_sensitive(item) for item in value]
