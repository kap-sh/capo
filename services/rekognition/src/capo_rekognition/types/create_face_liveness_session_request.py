"""Generated from Smithy shape ``com.amazonaws.rekognition#CreateFaceLivenessSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.client_request_token
    import capo_rekognition.types.create_face_liveness_session_request_settings
    import capo_rekognition.types.kms_key_id


class CreateFaceLivenessSessionRequest(TypedDict, closed=True):
    kms_key_id: NotRequired["capo_rekognition.types.kms_key_id.KmsKeyId"]
    """<p> The identifier for your AWS Key Management Service key (AWS KMS key). Used to encrypt audit images and reference images.</p>"""
    settings: NotRequired[
        "capo_rekognition.types.create_face_liveness_session_request_settings.CreateFaceLivenessSessionRequestSettings"
    ]
    """<p>A session settings object. It contains settings for the operation to be performed. For Face Liveness, it accepts <code>OutputConfig</code> and <code>AuditImagesLimit</code>.</p>"""
    client_request_token: NotRequired[
        "capo_rekognition.types.client_request_token.ClientRequestToken"
    ]
    """<p>Idempotent token is used to recognize the Face Liveness request. If the same token is used with multiple <code>CreateFaceLivenessSession</code> requests, the same session is returned. This token is employed to avoid unintentionally creating the same session multiple times.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateFaceLivenessSessionRequest) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    if "settings" in value:
        import capo_rekognition.types.create_face_liveness_session_request_settings

        out["Settings"] = (
            capo_rekognition.types.create_face_liveness_session_request_settings._serialize_aws_json_1_1(
                value["settings"]
            )
        )
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    return out
