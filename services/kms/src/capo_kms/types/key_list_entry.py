"""Generated from Smithy shape ``com.amazonaws.kms#KeyListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kms.types.arn_type
    import capo_kms.types.key_id_type


class KeyListEntry(TypedDict, closed=True):
    key_id: NotRequired["capo_kms.types.key_id_type.KeyIdType"]
    """<p>Unique identifier of the key.</p>"""
    key_arn: NotRequired["capo_kms.types.arn_type.ArnType"]
    """<p>ARN of the key.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> KeyListEntry:
    out: KeyListEntry = {}  # type: ignore[typeddict-item]
    if data.get("KeyId") is not None:
        out["key_id"] = data["KeyId"]
    if data.get("KeyArn") is not None:
        out["key_arn"] = data["KeyArn"]
    return out
