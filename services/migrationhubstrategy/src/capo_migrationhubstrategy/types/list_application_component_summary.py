"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListApplicationComponentSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.application_component_summary

ListApplicationComponentSummary: TypeAlias = list[
    "capo_migrationhubstrategy.types.application_component_summary.ApplicationComponentSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ListApplicationComponentSummary:
    import capo_migrationhubstrategy.types.application_component_summary

    out: ListApplicationComponentSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.application_component_summary.deserialize_json(
                item
            )
        )
    return out
