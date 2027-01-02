"""Generated from Smithy shape ``com.amazonaws.context#SqlValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.sql_value

SqlValueList: TypeAlias = list["capo_context.types.sql_value.SqlValue"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SqlValueList:
    import capo_context.types.sql_value

    out: SqlValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.sql_value._deserialize_cbor(item))
    return out
