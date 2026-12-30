"""Generated from Smithy shape ``com.amazonaws.pinpointemail#BlacklistEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.blacklist_entry

BlacklistEntries: TypeAlias = list[
    "capo_pinpoint_email.types.blacklist_entry.BlacklistEntry"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BlacklistEntries:
    import capo_pinpoint_email.types.blacklist_entry

    out: BlacklistEntries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint_email.types.blacklist_entry.deserialize_json(item))
    return out
