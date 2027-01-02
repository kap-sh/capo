"""Generated from Smithy shape ``com.amazonaws.eks#labelsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.label_key
    import capo_eks.types.label_value

labelsMap: TypeAlias = dict[
    "capo_eks.types.label_key.labelKey", "capo_eks.types.label_value.labelValue"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: labelsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> labelsMap:
    out: labelsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
