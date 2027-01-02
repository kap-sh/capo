"""Generated from Smithy shape ``com.amazonaws.cleanrooms#MemberSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.member_summary

MemberSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.member_summary.MemberSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberSummaryList:
    import capo_cleanrooms.types.member_summary

    out: MemberSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.member_summary._deserialize_json(item))
    return out
