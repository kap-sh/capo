"""Generated from Smithy shape ``com.amazonaws.context#SqlRowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.sql_row

SqlRowList: TypeAlias = list["capo_context.types.sql_row.SqlRow"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlRowList) -> list:
    import capo_context.types.sql_row

    out: list = []
    for item in value:
        out.append(capo_context.types.sql_row.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> SqlRowList:
    import capo_context.types.sql_row

    out: SqlRowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.sql_row.deserialize_cbor(item))
    return out
