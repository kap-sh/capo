"""Generated from Smithy shape ``com.amazonaws.lambda#LayersReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.layer

LayersReferenceList: TypeAlias = list["capo_lambda.types.layer.Layer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LayersReferenceList:
    import capo_lambda.types.layer

    out: LayersReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.layer._deserialize_json(item))
    return out
