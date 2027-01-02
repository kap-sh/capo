"""Generated from Smithy shape ``com.amazonaws.connect#SuccessfulBatchAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.successful_batch_association_summary

SuccessfulBatchAssociationSummaryList: TypeAlias = list[
    "capo_connect.types.successful_batch_association_summary.SuccessfulBatchAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuccessfulBatchAssociationSummaryList:
    import capo_connect.types.successful_batch_association_summary

    out: SuccessfulBatchAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.successful_batch_association_summary._deserialize_json(
                item
            )
        )
    return out
