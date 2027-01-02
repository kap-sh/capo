"""Generated from Smithy shape ``com.amazonaws.voiceid#EnrollmentConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.enrollment_job_fraud_detection_config
    import capo_voice_id.types.existing_enrollment_action


class EnrollmentConfig(TypedDict, closed=True):
    existing_enrollment_action: NotRequired[
        "capo_voice_id.types.existing_enrollment_action.ExistingEnrollmentAction"
    ]
    """<p> The action to take when the specified speaker is already enrolled in the specified domain. The default value is <code>SKIP</code>, which skips the enrollment for the existing speaker. Setting the value to <code>OVERWRITE</code> replaces the existing voice prints and enrollment audio stored for that speaker with new data generated from the latest audio.</p>"""
    fraud_detection_config: NotRequired[
        "capo_voice_id.types.enrollment_job_fraud_detection_config.EnrollmentJobFraudDetectionConfig"
    ]
    """<p>The fraud detection configuration to use for the speaker enrollment job.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EnrollmentConfig) -> dict:
    out: dict = {}
    if "existing_enrollment_action" in value:
        out["ExistingEnrollmentAction"] = value["existing_enrollment_action"]
    if "fraud_detection_config" in value:
        import capo_voice_id.types.enrollment_job_fraud_detection_config

        out["FraudDetectionConfig"] = (
            capo_voice_id.types.enrollment_job_fraud_detection_config._serialize_aws_json_1_0(
                value["fraud_detection_config"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> EnrollmentConfig:
    out: EnrollmentConfig = {}  # type: ignore[typeddict-item]
    if data.get("ExistingEnrollmentAction") is not None:
        out["existing_enrollment_action"] = data["ExistingEnrollmentAction"]
    if data.get("FraudDetectionConfig") is not None:
        import capo_voice_id.types.enrollment_job_fraud_detection_config

        out["fraud_detection_config"] = (
            capo_voice_id.types.enrollment_job_fraud_detection_config._deserialize_aws_json_1_0(
                data["FraudDetectionConfig"]
            )
        )
    return out
