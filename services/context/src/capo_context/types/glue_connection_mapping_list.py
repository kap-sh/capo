"""Generated from Smithy shape ``com.amazonaws.context#GlueConnectionMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.glue_connection_mapping

GlueConnectionMappingList: TypeAlias = list[
    "capo_context.types.glue_connection_mapping.GlueConnectionMapping"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GlueConnectionMappingList) -> list:
    import capo_context.types.glue_connection_mapping

    out: list = []
    for item in value:
        out.append(capo_context.types.glue_connection_mapping._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> GlueConnectionMappingList:
    import capo_context.types.glue_connection_mapping

    out: GlueConnectionMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.glue_connection_mapping._deserialize_cbor(item))
    return out
