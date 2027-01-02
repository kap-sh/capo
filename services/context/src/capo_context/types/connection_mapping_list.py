"""Generated from Smithy shape ``com.amazonaws.context#ConnectionMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.connection_mapping

ConnectionMappingList: TypeAlias = list[
    "capo_context.types.connection_mapping.ConnectionMapping"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionMappingList) -> list:
    import capo_context.types.connection_mapping

    out: list = []
    for item in value:
        out.append(capo_context.types.connection_mapping._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ConnectionMappingList:
    import capo_context.types.connection_mapping

    out: ConnectionMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.connection_mapping._deserialize_cbor(item))
    return out
