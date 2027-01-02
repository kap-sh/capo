"""Generated from Smithy shape ``com.amazonaws.interconnect#GetEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.environment_id


class GetEnvironmentRequest(TypedDict, closed=True):
    id: "capo_interconnect.types.environment_id.EnvironmentId"
    """<p>The identifier of the specific <a>Environment</a> to describe.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetEnvironmentRequest) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetEnvironmentRequest) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out
