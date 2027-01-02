"""Generated from Smithy shape ``com.amazonaws.elementalinference#DictionarySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.dictionary_summary

DictionarySummaryList: TypeAlias = list[
    "capo_elementalinference.types.dictionary_summary.DictionarySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DictionarySummaryList:
    import capo_elementalinference.types.dictionary_summary

    out: DictionarySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elementalinference.types.dictionary_summary._deserialize_json(item)
        )
    return out
