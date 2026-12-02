"""Generated from Smithy shape ``com.amazonaws.context#GetConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.connection_identifier


class GetConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier"
    """<p>The connection to return, by its ID (which starts with <code>conn-</code>) or its ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetConnectionRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    return out


def deserialize_cbor(data: dict) -> GetConnectionRequest:
    out: GetConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    else:
        out["connection_id"] = ""
    return out
