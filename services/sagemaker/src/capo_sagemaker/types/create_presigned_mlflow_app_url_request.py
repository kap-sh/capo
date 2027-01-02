"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreatePresignedMlflowAppUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.expires_in_seconds
    import capo_sagemaker.types.mlflow_app_arn
    import capo_sagemaker.types.session_expiration_duration_in_seconds


class CreatePresignedMlflowAppUrlRequest(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.mlflow_app_arn.MlflowAppArn"]
    """<p>The ARN of the MLflow App to connect to your MLflow UI.</p>"""
    expires_in_seconds: NotRequired[
        "capo_sagemaker.types.expires_in_seconds.ExpiresInSeconds"
    ]
    """<p>The duration in seconds that your presigned URL is valid. The presigned URL can be used only once.</p>"""
    session_expiration_duration_in_seconds: NotRequired[
        "capo_sagemaker.types.session_expiration_duration_in_seconds.SessionExpirationDurationInSeconds"
    ]
    """<p>The duration in seconds that your presigned URL is valid. The presigned URL can be used only once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePresignedMlflowAppUrlRequest) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "expires_in_seconds" in value:
        out["ExpiresInSeconds"] = value["expires_in_seconds"]
    if "session_expiration_duration_in_seconds" in value:
        out["SessionExpirationDurationInSeconds"] = value[
            "session_expiration_duration_in_seconds"
        ]
    return out
