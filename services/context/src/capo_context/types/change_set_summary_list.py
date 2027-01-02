"""Generated from Smithy shape ``com.amazonaws.context#ChangeSetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.change_set_summary

ChangeSetSummaryList: TypeAlias = list[
    "capo_context.types.change_set_summary.ChangeSetSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ChangeSetSummaryList:
    import capo_context.types.change_set_summary

    out: ChangeSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.change_set_summary._deserialize_cbor(item))
    return out
