"""Generated from Smithy shape ``com.amazonaws.appintegrations#DataIntegrationAssociationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.data_integration_association_summary

DataIntegrationAssociationsList: TypeAlias = list[
    "capo_appintegrations.types.data_integration_association_summary.DataIntegrationAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataIntegrationAssociationsList:
    import capo_appintegrations.types.data_integration_association_summary

    out: DataIntegrationAssociationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appintegrations.types.data_integration_association_summary._deserialize_json(
                item
            )
        )
    return out
