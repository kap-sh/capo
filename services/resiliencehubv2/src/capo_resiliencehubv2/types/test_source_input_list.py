"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestSourceInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_source_input

TestSourceInputList: TypeAlias = list[
    "capo_resiliencehubv2.types.test_source_input.TestSourceInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestSourceInputList) -> list:
    import capo_resiliencehubv2.types.test_source_input

    out: list = []
    for item in value:
        out.append(capo_resiliencehubv2.types.test_source_input._serialize_json(item))
    return out
