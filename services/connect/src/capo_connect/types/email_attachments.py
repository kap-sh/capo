"""Generated from Smithy shape ``com.amazonaws.connect#EmailAttachments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_attachment

EmailAttachments: TypeAlias = list[
    "capo_connect.types.email_attachment.EmailAttachment"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailAttachments) -> list:
    import capo_connect.types.email_attachment

    out: list = []
    for item in value:
        out.append(capo_connect.types.email_attachment._serialize_json(item))
    return out
