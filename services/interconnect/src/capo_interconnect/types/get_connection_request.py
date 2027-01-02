"""Generated from Smithy shape ``com.amazonaws.interconnect#GetConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.connection_id


class GetConnectionRequest(TypedDict, closed=True):
    identifier: "capo_interconnect.types.connection_id.ConnectionId"
    """<p>The identifier of the requested <a>Connection</a> </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetConnectionRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetConnectionRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out
