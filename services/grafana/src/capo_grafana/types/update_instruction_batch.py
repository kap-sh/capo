"""Generated from Smithy shape ``com.amazonaws.grafana#UpdateInstructionBatch``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.update_instruction

UpdateInstructionBatch: TypeAlias = list[
    "capo_grafana.types.update_instruction.UpdateInstruction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateInstructionBatch) -> list:
    import capo_grafana.types.update_instruction

    out: list = []
    for item in value:
        out.append(capo_grafana.types.update_instruction._serialize_json(item))
    return out
