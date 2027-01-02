"""Generated from Smithy shape ``com.amazonaws.qbusiness#Messages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.message

Messages: TypeAlias = list["capo_qbusiness.types.message.Message"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Messages:
    import capo_qbusiness.types.message

    out: Messages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.message._deserialize_json(item))
    return out
