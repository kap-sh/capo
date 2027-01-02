"""Generated from Smithy shape ``com.amazonaws.managedblockchain#AccessorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.accessor_summary

AccessorSummaryList: TypeAlias = list[
    "capo_managedblockchain.types.accessor_summary.AccessorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessorSummaryList:
    import capo_managedblockchain.types.accessor_summary

    out: AccessorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain.types.accessor_summary._deserialize_json(item)
        )
    return out
