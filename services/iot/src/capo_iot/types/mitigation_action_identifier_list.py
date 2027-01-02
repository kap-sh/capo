"""Generated from Smithy shape ``com.amazonaws.iot#MitigationActionIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action_identifier

MitigationActionIdentifierList: TypeAlias = list[
    "capo_iot.types.mitigation_action_identifier.MitigationActionIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MitigationActionIdentifierList:
    import capo_iot.types.mitigation_action_identifier

    out: MitigationActionIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.mitigation_action_identifier._deserialize_json(item))
    return out
