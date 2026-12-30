"""Generated from Smithy shape ``com.amazonaws.managedblockchain#MemberSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.member_summary

MemberSummaryList: TypeAlias = list[
    "capo_managedblockchain.types.member_summary.MemberSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> MemberSummaryList:
    import capo_managedblockchain.types.member_summary

    out: MemberSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_managedblockchain.types.member_summary.deserialize_json(item))
    return out
