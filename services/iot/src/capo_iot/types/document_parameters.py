"""Generated from Smithy shape ``com.amazonaws.iot#DocumentParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.document_parameter

DocumentParameters: TypeAlias = list[
    "capo_iot.types.document_parameter.DocumentParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentParameters:
    import capo_iot.types.document_parameter

    out: DocumentParameters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.document_parameter._deserialize_json(item))
    return out
