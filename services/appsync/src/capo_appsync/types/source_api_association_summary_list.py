"""Generated from Smithy shape ``com.amazonaws.appsync#SourceApiAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.source_api_association_summary

SourceApiAssociationSummaryList: TypeAlias = list[
    "capo_appsync.types.source_api_association_summary.SourceApiAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceApiAssociationSummaryList:
    import capo_appsync.types.source_api_association_summary

    out: SourceApiAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appsync.types.source_api_association_summary._deserialize_json(item)
        )
    return out
