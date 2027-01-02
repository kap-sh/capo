"""Generated from Smithy shape ``com.amazonaws.connect#VocabularySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.vocabulary_summary

VocabularySummaryList: TypeAlias = list[
    "capo_connect.types.vocabulary_summary.VocabularySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VocabularySummaryList:
    import capo_connect.types.vocabulary_summary

    out: VocabularySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.vocabulary_summary._deserialize_json(item))
    return out
