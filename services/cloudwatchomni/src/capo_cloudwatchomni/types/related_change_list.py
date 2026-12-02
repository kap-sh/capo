"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RelatedChangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.related_change

RelatedChangeList: TypeAlias = list[
    "capo_cloudwatchomni.types.related_change.RelatedChange"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RelatedChangeList) -> list:
    import capo_cloudwatchomni.types.related_change

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.related_change.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> RelatedChangeList:
    import capo_cloudwatchomni.types.related_change

    out: RelatedChangeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.related_change.deserialize_cbor(item))
    return out
