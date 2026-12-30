"""Generated from Smithy shape ``com.amazonaws.resiliencehub#FieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.field

FieldList: TypeAlias = list["capo_resiliencehub.types.field.Field"]


# --- restJson1 ser/de ---
def serialize_json(value: FieldList) -> list:
    import capo_resiliencehub.types.field

    out: list = []
    for item in value:
        out.append(capo_resiliencehub.types.field.serialize_json(item))
    return out
