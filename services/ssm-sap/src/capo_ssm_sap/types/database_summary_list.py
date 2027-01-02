"""Generated from Smithy shape ``com.amazonaws.ssmsap#DatabaseSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.database_summary

DatabaseSummaryList: TypeAlias = list[
    "capo_ssm_sap.types.database_summary.DatabaseSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatabaseSummaryList:
    import capo_ssm_sap.types.database_summary

    out: DatabaseSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.database_summary._deserialize_json(item))
    return out
