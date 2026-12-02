"""Generated from Smithy shape ``com.amazonaws.context#SqlType``."""

from typing import Literal, TypeAlias, cast

"""<p>The portable SQL type of a result column. It determines which <code>SqlValue</code> member holds the column's values.</p>"""
SqlType: TypeAlias = Literal[
    "BOOLEAN",
    "TINYINT",
    "SMALLINT",
    "INTEGER",
    "BIGINT",
    "REAL",
    "DOUBLE",
    "DECIMAL",
    "VARCHAR",
    "VARBINARY",
    "DATE",
    "TIME",
    "TIMESTAMP",
    "INTERVAL",
    "ARRAY",
    "STRUCT",
    "MAP",
    "UNKNOWN",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlType) -> str:
    return value


def deserialize_cbor(data: str) -> SqlType:
    return cast(SqlType, data)
