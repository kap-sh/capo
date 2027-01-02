"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#OverallTestResultItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.overall_test_result_item

OverallTestResultItemList: TypeAlias = list[
    "capo_lex_models_v2.types.overall_test_result_item.OverallTestResultItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OverallTestResultItemList:
    import capo_lex_models_v2.types.overall_test_result_item

    out: OverallTestResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.overall_test_result_item._deserialize_json(item)
        )
    return out
