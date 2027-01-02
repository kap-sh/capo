"""Generated from Smithy shape ``com.amazonaws.appintegrations#DataIntegrationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.data_integration_summary

DataIntegrationsList: TypeAlias = list[
    "capo_appintegrations.types.data_integration_summary.DataIntegrationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataIntegrationsList:
    import capo_appintegrations.types.data_integration_summary

    out: DataIntegrationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appintegrations.types.data_integration_summary._deserialize_json(item)
        )
    return out
