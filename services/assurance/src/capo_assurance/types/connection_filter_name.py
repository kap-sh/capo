"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>An attribute of a connection that <code>ListEnvironmentConnections</code> can filter on.</p>"""
ConnectionFilterName: TypeAlias = Literal["connection-type",]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionFilterName) -> str:
    return value


def deserialize_cbor(data: str) -> ConnectionFilterName:
    return cast(ConnectionFilterName, data)
