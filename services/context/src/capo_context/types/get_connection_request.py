"""Generated from Smithy shape ``com.amazonaws.context#GetConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.connection_identifier


class GetConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier"
    """<p>The connection to return, by its ID (which starts with <code>conn-</code>) or its ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetConnectionRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    return out
