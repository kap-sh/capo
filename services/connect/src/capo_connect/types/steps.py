"""Generated from Smithy shape ``com.amazonaws.connect#Steps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.step

Steps: TypeAlias = list["capo_connect.types.step.Step"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Steps:
    import capo_connect.types.step

    out: Steps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.step._deserialize_json(item))
    return out
