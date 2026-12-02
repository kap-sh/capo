"""Generated from Smithy shape ``com.amazonaws.context#ConnectionFailureCode``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason a connection failed.</p>"""
ConnectionFailureCode: TypeAlias = Literal["GLUE_CONNECTION_UNAVAILABLE",]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionFailureCode) -> str:
    return value


def deserialize_cbor(data: str) -> ConnectionFailureCode:
    return cast(ConnectionFailureCode, data)
