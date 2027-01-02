"""Generated from Smithy shape ``com.amazonaws.applicationsignals#BatchUpdateExclusionWindowsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.batch_update_exclusion_windows_error

BatchUpdateExclusionWindowsErrors: TypeAlias = list[
    "capo_application_signals.types.batch_update_exclusion_windows_error.BatchUpdateExclusionWindowsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateExclusionWindowsErrors:
    import capo_application_signals.types.batch_update_exclusion_windows_error

    out: BatchUpdateExclusionWindowsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.batch_update_exclusion_windows_error._deserialize_json(
                item
            )
        )
    return out
