"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeLocationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_location

CodeLocationList: TypeAlias = list[
    "capo_securityagent.types.code_location.CodeLocation"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CodeLocationList:
    import capo_securityagent.types.code_location

    out: CodeLocationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.code_location.deserialize_json(item))
    return out
