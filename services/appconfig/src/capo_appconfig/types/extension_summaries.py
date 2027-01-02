"""Generated from Smithy shape ``com.amazonaws.appconfig#ExtensionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.extension_summary

ExtensionSummaries: TypeAlias = list[
    "capo_appconfig.types.extension_summary.ExtensionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExtensionSummaries:
    import capo_appconfig.types.extension_summary

    out: ExtensionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.extension_summary._deserialize_json(item))
    return out
