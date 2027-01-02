"""Generated from Smithy shape ``com.amazonaws.context#SqlTableReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.sql_table_reference

SqlTableReferenceList: TypeAlias = list[
    "capo_context.types.sql_table_reference.SqlTableReference"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SqlTableReferenceList) -> list:
    import capo_context.types.sql_table_reference

    out: list = []
    for item in value:
        out.append(capo_context.types.sql_table_reference._serialize_cbor(item))
    return out
