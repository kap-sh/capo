"""Generated from Smithy shape ``com.amazonaws.appstream#DrainSessionInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.string


class DrainSessionInstanceRequest(TypedDict, closed=True):
    session_id: NotRequired["capo_appstream.types.string.String"]
    """<p>The identifier of the streaming session.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DrainSessionInstanceRequest) -> dict:
    out: dict = {}
    if "session_id" in value:
        out["SessionId"] = value["session_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DrainSessionInstanceRequest) -> dict:
    out: dict = {}
    if "session_id" in value:
        out["SessionId"] = value["session_id"]
    return out
