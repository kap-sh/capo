"""Generated from Smithy shape ``com.amazonaws.connect#InitiationMethodList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_initiation_method

InitiationMethodList: TypeAlias = list[
    "capo_connect.types.contact_initiation_method.ContactInitiationMethod"
]


# --- restJson1 ser/de ---
def serialize_json(value: InitiationMethodList) -> list:
    import capo_connect.types.contact_initiation_method

    out: list = []
    for item in value:
        out.append(capo_connect.types.contact_initiation_method.serialize_json(item))
    return out
