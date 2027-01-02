"""Generated from Smithy shape ``com.amazonaws.shield#DeleteProtectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_shield.types.protection_id


class DeleteProtectionRequest(TypedDict, closed=True):
    protection_id: "capo_shield.types.protection_id.ProtectionId"
    """<p>The unique identifier (ID) for the <a>Protection</a> object to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteProtectionRequest) -> dict:
    out: dict = {}
    out["ProtectionId"] = value["protection_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteProtectionRequest) -> dict:
    out: dict = {}
    out["ProtectionId"] = value["protection_id"]
    return out
