"""Generated from Smithy shape ``com.amazonaws.quicksight#SuccessfulKeyRegistrationEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.successful_key_registration_entry

SuccessfulKeyRegistrationEntries: TypeAlias = list[
    "capo_quicksight.types.successful_key_registration_entry.SuccessfulKeyRegistrationEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuccessfulKeyRegistrationEntries:
    import capo_quicksight.types.successful_key_registration_entry

    out: SuccessfulKeyRegistrationEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.successful_key_registration_entry._deserialize_json(
                item
            )
        )
    return out
