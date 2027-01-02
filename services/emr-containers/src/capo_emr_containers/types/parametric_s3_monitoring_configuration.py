"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ParametricS3MonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.kms_key_arn
    import capo_emr_containers.types.uri_string


class ParametricS3MonitoringConfiguration(TypedDict, closed=True):
    log_uri: NotRequired["capo_emr_containers.types.uri_string.UriString"]
    """<p>Amazon S3 destination URI for log publishing.</p>"""
    encryption_key_arn: NotRequired["capo_emr_containers.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the encryption key used to encrypt the logs stored in Amazon S3, specified using job template parameters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParametricS3MonitoringConfiguration) -> dict:
    out: dict = {}
    if "log_uri" in value:
        out["logUri"] = value["log_uri"]
    if "encryption_key_arn" in value:
        out["encryptionKeyArn"] = value["encryption_key_arn"]
    return out


def _deserialize_json(data: dict) -> ParametricS3MonitoringConfiguration:
    out: ParametricS3MonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("logUri") is not None:
        out["log_uri"] = data["logUri"]
    if data.get("encryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["encryptionKeyArn"]
    return out
