"""Generated from Smithy shape ``com.amazonaws.appintegrations#ApplicationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.application_summary

ApplicationsList: TypeAlias = list[
    "capo_appintegrations.types.application_summary.ApplicationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationsList:
    import capo_appintegrations.types.application_summary

    out: ApplicationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appintegrations.types.application_summary._deserialize_json(item)
        )
    return out
