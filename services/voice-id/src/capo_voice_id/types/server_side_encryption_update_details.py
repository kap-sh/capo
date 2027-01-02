"""Generated from Smithy shape ``com.amazonaws.voiceid#ServerSideEncryptionUpdateDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.kms_key_id
    import capo_voice_id.types.server_side_encryption_update_status
    import capo_voice_id.types.string


class ServerSideEncryptionUpdateDetails(TypedDict, closed=True):
    old_kms_key_id: NotRequired["capo_voice_id.types.kms_key_id.KmsKeyId"]
    """<p>The previous KMS key ID the domain was encrypted with, before ServerSideEncryptionConfiguration was updated to a new KMS key ID.</p>"""
    update_status: NotRequired[
        "capo_voice_id.types.server_side_encryption_update_status.ServerSideEncryptionUpdateStatus"
    ]
    """<p>Status of the server-side encryption update. During an update, if there is an issue with the domain's current or old KMS key ID, such as an inaccessible or disabled key, then the status is FAILED. In order to resolve this, the key needs to be made accessible, and then an UpdateDomain call with the existing server-side encryption configuration will re-attempt this update process.</p>"""
    message: NotRequired["capo_voice_id.types.string.String"]
    """<p>Message explaining the current UpdateStatus. When the UpdateStatus is FAILED, this message explains the cause of the failure.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ServerSideEncryptionUpdateDetails:
    out: ServerSideEncryptionUpdateDetails = {}  # type: ignore[typeddict-item]
    if data.get("OldKmsKeyId") is not None:
        out["old_kms_key_id"] = data["OldKmsKeyId"]
    if data.get("UpdateStatus") is not None:
        out["update_status"] = data["UpdateStatus"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
