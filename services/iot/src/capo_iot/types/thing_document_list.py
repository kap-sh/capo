"""Generated from Smithy shape ``com.amazonaws.iot#ThingDocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_document

ThingDocumentList: TypeAlias = list["capo_iot.types.thing_document.ThingDocument"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThingDocumentList:
    import capo_iot.types.thing_document

    out: ThingDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.thing_document._deserialize_json(item))
    return out
