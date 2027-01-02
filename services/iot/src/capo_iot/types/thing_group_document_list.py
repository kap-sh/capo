"""Generated from Smithy shape ``com.amazonaws.iot#ThingGroupDocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_group_document

ThingGroupDocumentList: TypeAlias = list[
    "capo_iot.types.thing_group_document.ThingGroupDocument"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThingGroupDocumentList:
    import capo_iot.types.thing_group_document

    out: ThingGroupDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.thing_group_document._deserialize_json(item))
    return out
