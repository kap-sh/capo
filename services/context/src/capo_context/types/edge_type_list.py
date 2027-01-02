"""Generated from Smithy shape ``com.amazonaws.context#EdgeTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.edge_type_name

EdgeTypeList: TypeAlias = list["capo_context.types.edge_type_name.EdgeTypeName"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EdgeTypeList) -> list:
    return list(value)
