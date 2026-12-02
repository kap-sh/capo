"""Generated from Smithy shape ``com.amazonaws.context#ConnectionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>A connection's lifecycle status. Valid values:</p> <ul> <li> <p> <code>CREATING</code> - Validation or provisioning is still in progress.</p> </li> <li> <p> <code>ACTIVE</code> - The data source is reachable and, for a third-party connection, AWS Glue has provisioned catalog synchronization and returned its crawler ARN. This does not mean a crawl has started or completed.</p> </li> <li> <p> <code>UPDATING</code> - The connection is being updated.</p> </li> <li> <p> <code>DELETING</code> - The connection is being deleted.</p> </li> <li> <p> <code>FAILED</code> - Validation or provisioning failed terminally.</p> </li> </ul>"""
ConnectionStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "UPDATING",
    "DELETING",
    "FAILED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ConnectionStatus:
    return cast(ConnectionStatus, data)
