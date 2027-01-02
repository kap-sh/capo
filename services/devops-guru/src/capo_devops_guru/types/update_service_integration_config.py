"""Generated from Smithy shape ``com.amazonaws.devopsguru#UpdateServiceIntegrationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.kms_server_side_encryption_integration_config
    import capo_devops_guru.types.logs_anomaly_detection_integration_config
    import capo_devops_guru.types.ops_center_integration_config


class UpdateServiceIntegrationConfig(TypedDict, closed=True):
    ops_center: NotRequired[
        "capo_devops_guru.types.ops_center_integration_config.OpsCenterIntegrationConfig"
    ]
    logs_anomaly_detection: NotRequired[
        "capo_devops_guru.types.logs_anomaly_detection_integration_config.LogsAnomalyDetectionIntegrationConfig"
    ]
    """<p> Information about whether DevOps Guru is configured to perform log anomaly detection on Amazon CloudWatch log groups. </p>"""
    kms_server_side_encryption: NotRequired[
        "capo_devops_guru.types.kms_server_side_encryption_integration_config.KMSServerSideEncryptionIntegrationConfig"
    ]
    """<p> Information about whether DevOps Guru is configured to encrypt server-side data using KMS. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateServiceIntegrationConfig) -> dict:
    out: dict = {}
    if "ops_center" in value:
        import capo_devops_guru.types.ops_center_integration_config

        out["OpsCenter"] = (
            capo_devops_guru.types.ops_center_integration_config._serialize_json(
                value["ops_center"]
            )
        )
    if "logs_anomaly_detection" in value:
        import capo_devops_guru.types.logs_anomaly_detection_integration_config

        out["LogsAnomalyDetection"] = (
            capo_devops_guru.types.logs_anomaly_detection_integration_config._serialize_json(
                value["logs_anomaly_detection"]
            )
        )
    if "kms_server_side_encryption" in value:
        import capo_devops_guru.types.kms_server_side_encryption_integration_config

        out["KMSServerSideEncryption"] = (
            capo_devops_guru.types.kms_server_side_encryption_integration_config._serialize_json(
                value["kms_server_side_encryption"]
            )
        )
    return out
