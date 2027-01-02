"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestSetTurnRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.test_set_turn_record

TestSetTurnRecordList: TypeAlias = list[
    "capo_lex_models_v2.types.test_set_turn_record.TestSetTurnRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestSetTurnRecordList:
    import capo_lex_models_v2.types.test_set_turn_record

    out: TestSetTurnRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.test_set_turn_record._deserialize_json(item)
        )
    return out
