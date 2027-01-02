"""Generated from Smithy shape ``com.amazonaws.taxsettings#AccountIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_taxsettings.types.account_id

AccountIds: TypeAlias = list["capo_taxsettings.types.account_id.AccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> AccountIds:
    return [item for item in data if item is not None]
