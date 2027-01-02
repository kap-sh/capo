"""Generated from Smithy shape ``com.amazonaws.eks#RepairAction``."""

from typing import Literal, TypeAlias, cast

RepairAction: TypeAlias = Literal[
    "Replace",
    "Reboot",
    "NoAction",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RepairAction) -> str:
    return value


def _deserialize_json(data: str) -> RepairAction:
    return cast(RepairAction, data)
