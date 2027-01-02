"""Generated from Smithy shape ``com.amazonaws.auditmanager#ControlComments``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.control_comment

ControlComments: TypeAlias = list[
    "capo_auditmanager.types.control_comment.ControlComment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlComments:
    import capo_auditmanager.types.control_comment

    out: ControlComments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.control_comment._deserialize_json(item))
    return out


def _redact_sensitive(value: ControlComments) -> list[Any]:
    import capo_auditmanager.types.control_comment

    return [
        capo_auditmanager.types.control_comment._redact_sensitive(item)
        for item in value
    ]
