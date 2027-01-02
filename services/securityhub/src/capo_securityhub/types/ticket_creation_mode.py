"""Generated from Smithy shape ``com.amazonaws.securityhub#TicketCreationMode``."""

from typing import Literal, TypeAlias

"""<p>The mode for creating a ticket.</p>"""
TicketCreationMode: TypeAlias = Literal["DRYRUN",]


# --- restJson1 ser/de ---
def _serialize_json(value: TicketCreationMode) -> str:
    return value
