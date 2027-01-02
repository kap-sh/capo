"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#DeleteHsmResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.hsm_id


class DeleteHsmResponse(TypedDict, closed=True):
    hsm_id: NotRequired["capo_cloudhsm_v2.types.hsm_id.HsmId"]
    """<p>The identifier (ID) of the HSM that was deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteHsmResponse:
    out: DeleteHsmResponse = {}  # type: ignore[typeddict-item]
    if data.get("HsmId") is not None:
        out["hsm_id"] = data["HsmId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteHsmResponse:
    out: DeleteHsmResponse = {}  # type: ignore[typeddict-item]
    if data.get("HsmId") is not None:
        out["hsm_id"] = data["HsmId"]
    return out
