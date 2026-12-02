"""Generated from Smithy shape ``com.amazonaws.athena#ClassificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.classification

ClassificationList: TypeAlias = list["capo_athena.types.classification.Classification"]


# --- restJson1 ser/de ---
def serialize_json(value: ClassificationList) -> list:
    import capo_athena.types.classification

    out: list = []
    for item in value:
        out.append(capo_athena.types.classification.serialize_json(item))
    return out


def deserialize_json(data: list) -> ClassificationList:
    import capo_athena.types.classification

    out: ClassificationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.classification.deserialize_json(item))
    return out
