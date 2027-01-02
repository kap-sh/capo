"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionFilterName``."""

from typing import Literal, TypeAlias

"""<p>An attribute of a connection that <code>ListEnvironmentConnections</code> can filter on.</p>"""
ConnectionFilterName: TypeAlias = Literal["connection-type",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionFilterName) -> str:
    return value
