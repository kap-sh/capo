"""Generated from Smithy shape ``com.amazonaws.kms#RotateKeyOnDemandResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kms.types.key_id_type


class RotateKeyOnDemandResponse(TypedDict, closed=True):
    key_id: NotRequired["capo_kms.types.key_id_type.KeyIdType"]
    """<p>Identifies the symmetric encryption KMS key that you initiated on-demand rotation on.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RotateKeyOnDemandResponse:
    out: RotateKeyOnDemandResponse = {}  # type: ignore[typeddict-item]
    if data.get("KeyId") is not None:
        out["key_id"] = data["KeyId"]
    return out
