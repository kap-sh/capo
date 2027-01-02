"""Generated from Smithy shape ``com.amazonaws.connect#EmailRecipientsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_recipient

EmailRecipientsList: TypeAlias = list[
    "capo_connect.types.email_recipient.EmailRecipient"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EmailRecipientsList:
    import capo_connect.types.email_recipient

    out: EmailRecipientsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.email_recipient._deserialize_json(item))
    return out
