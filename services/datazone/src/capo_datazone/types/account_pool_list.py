"""Generated from Smithy shape ``com.amazonaws.datazone#AccountPoolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.account_pool_id

AccountPoolList: TypeAlias = list["capo_datazone.types.account_pool_id.AccountPoolId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountPoolList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AccountPoolList:
    return [item for item in data if item is not None]
