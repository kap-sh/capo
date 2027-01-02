"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_type

ContactFlowTypes: TypeAlias = list[
    "capo_connect.types.contact_flow_type.ContactFlowType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactFlowTypes) -> list:
    import capo_connect.types.contact_flow_type

    out: list = []
    for item in value:
        out.append(capo_connect.types.contact_flow_type._serialize_json(item))
    return out
