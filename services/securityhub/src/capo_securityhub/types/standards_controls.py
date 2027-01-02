"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.standards_control

StandardsControls: TypeAlias = list[
    "capo_securityhub.types.standards_control.StandardsControl"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StandardsControls:
    import capo_securityhub.types.standards_control

    out: StandardsControls = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.standards_control._deserialize_json(item))
    return out
