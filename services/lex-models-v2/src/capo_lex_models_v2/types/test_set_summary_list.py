"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestSetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.test_set_summary

TestSetSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.test_set_summary.TestSetSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TestSetSummaryList:
    import capo_lex_models_v2.types.test_set_summary

    out: TestSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.test_set_summary.deserialize_json(item))
    return out
