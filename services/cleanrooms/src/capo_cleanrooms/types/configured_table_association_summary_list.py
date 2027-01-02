"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredTableAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_association_summary

ConfiguredTableAssociationSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.configured_table_association_summary.ConfiguredTableAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfiguredTableAssociationSummaryList:
    import capo_cleanrooms.types.configured_table_association_summary

    out: ConfiguredTableAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.configured_table_association_summary._deserialize_json(
                item
            )
        )
    return out
