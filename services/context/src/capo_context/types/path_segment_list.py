"""Generated from Smithy shape ``com.amazonaws.context#PathSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.path_segment

PathSegmentList: TypeAlias = list["capo_context.types.path_segment.PathSegment"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PathSegmentList) -> list:
    import capo_context.types.path_segment

    out: list = []
    for item in value:
        out.append(capo_context.types.path_segment.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> PathSegmentList:
    import capo_context.types.path_segment

    out: PathSegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.path_segment.deserialize_cbor(item))
    return out
