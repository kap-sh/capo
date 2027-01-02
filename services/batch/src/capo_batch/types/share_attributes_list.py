"""Generated from Smithy shape ``com.amazonaws.batch#ShareAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.share_attributes

ShareAttributesList: TypeAlias = list[
    "capo_batch.types.share_attributes.ShareAttributes"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ShareAttributesList) -> list:
    import capo_batch.types.share_attributes

    out: list = []
    for item in value:
        out.append(capo_batch.types.share_attributes._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ShareAttributesList:
    import capo_batch.types.share_attributes

    out: ShareAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.share_attributes._deserialize_json(item))
    return out
