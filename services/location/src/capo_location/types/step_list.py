"""Generated from Smithy shape ``com.amazonaws.location#StepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.step

StepList: TypeAlias = list["capo_location.types.step.Step"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepList:
    import capo_location.types.step

    out: StepList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.step._deserialize_json(item))
    return out


def _redact_sensitive(value: StepList) -> list[Any]:
    import capo_location.types.step

    return [capo_location.types.step._redact_sensitive(item) for item in value]
