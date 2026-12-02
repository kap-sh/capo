"""Generated from Smithy shape ``com.amazonaws.context#EdgeTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.edge_type_name

EdgeTypeList: TypeAlias = list["capo_context.types.edge_type_name.EdgeTypeName"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EdgeTypeList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> EdgeTypeList:
    return [item for item in data if item is not None]
