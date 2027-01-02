"""Generated from Smithy shape ``com.amazonaws.securityagent#StepList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.step

StepList: TypeAlias = list["capo_securityagent.types.step.Step"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepList:
    import capo_securityagent.types.step

    out: StepList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.step._deserialize_json(item))
    return out
