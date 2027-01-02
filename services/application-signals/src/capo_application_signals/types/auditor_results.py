"""Generated from Smithy shape ``com.amazonaws.applicationsignals#AuditorResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.auditor_result

AuditorResults: TypeAlias = list[
    "capo_application_signals.types.auditor_result.AuditorResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuditorResults:
    import capo_application_signals.types.auditor_result

    out: AuditorResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.auditor_result._deserialize_json(item)
        )
    return out
