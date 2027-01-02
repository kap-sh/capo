"""Generated from Smithy shape ``com.amazonaws.mailmanager#DeleteRelayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.relay_id


class DeleteRelayRequest(TypedDict, closed=True):
    relay_id: "capo_mailmanager.types.relay_id.RelayId"
    """<p>The unique relay identifier.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteRelayRequest) -> dict:
    out: dict = {}
    out["RelayId"] = value["relay_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteRelayRequest) -> dict:
    out: dict = {}
    out["RelayId"] = value["relay_id"]
    return out
