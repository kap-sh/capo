"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ExclusionWindows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.exclusion_window

ExclusionWindows: TypeAlias = list[
    "capo_application_signals.types.exclusion_window.ExclusionWindow"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExclusionWindows) -> list:
    import capo_application_signals.types.exclusion_window

    out: list = []
    for item in value:
        out.append(
            capo_application_signals.types.exclusion_window._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ExclusionWindows:
    import capo_application_signals.types.exclusion_window

    out: ExclusionWindows = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.exclusion_window._deserialize_json(item)
        )
    return out
