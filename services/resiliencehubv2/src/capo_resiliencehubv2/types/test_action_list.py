"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_action

TestActionList: TypeAlias = list["capo_resiliencehubv2.types.test_action.TestAction"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestActionList:
    import capo_resiliencehubv2.types.test_action

    out: TestActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.test_action._deserialize_json(item))
    return out
