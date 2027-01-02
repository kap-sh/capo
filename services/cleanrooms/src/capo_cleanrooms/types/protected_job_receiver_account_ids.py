"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobReceiverAccountIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.account_id

ProtectedJobReceiverAccountIds: TypeAlias = list[
    "capo_cleanrooms.types.account_id.AccountId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProtectedJobReceiverAccountIds:
    return [item for item in data if item is not None]
