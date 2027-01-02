"""Generated from Smithy shape ``com.amazonaws.quicksight#FailedKeyRegistrationEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.failed_key_registration_entry

FailedKeyRegistrationEntries: TypeAlias = list[
    "capo_quicksight.types.failed_key_registration_entry.FailedKeyRegistrationEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedKeyRegistrationEntries:
    import capo_quicksight.types.failed_key_registration_entry

    out: FailedKeyRegistrationEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.failed_key_registration_entry._deserialize_json(item)
        )
    return out
