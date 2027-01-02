"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskHeaderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridgev2.types.msk_header

MskHeaderList: TypeAlias = list["capo_eventbridgev2.types.msk_header.MskHeader"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MskHeaderList) -> list:
    import capo_eventbridgev2.types.msk_header

    out: list = []
    for item in value:
        out.append(capo_eventbridgev2.types.msk_header._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> MskHeaderList:
    import capo_eventbridgev2.types.msk_header

    out: MskHeaderList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eventbridgev2.types.msk_header._deserialize_cbor(item))
    return out
