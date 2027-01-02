"""Generated from Smithy shape ``com.amazonaws.backup#FrameworkControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.framework_control

FrameworkControls: TypeAlias = list[
    "capo_backup.types.framework_control.FrameworkControl"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FrameworkControls) -> list:
    import capo_backup.types.framework_control

    out: list = []
    for item in value:
        out.append(capo_backup.types.framework_control._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FrameworkControls:
    import capo_backup.types.framework_control

    out: FrameworkControls = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.framework_control._deserialize_json(item))
    return out
