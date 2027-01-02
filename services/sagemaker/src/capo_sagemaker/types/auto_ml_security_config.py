"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLSecurityConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.kms_key_id
    import capo_sagemaker.types.vpc_config


class AutoMLSecurityConfig(TypedDict, closed=True):
    volume_kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The key used to encrypt stored data.</p>"""
    enable_inter_container_traffic_encryption: NotRequired[
        "capo_sagemaker.types.boolean.Boolean"
    ]
    """<p>Whether to use traffic encryption between the container layers.</p>"""
    vpc_config: NotRequired["capo_sagemaker.types.vpc_config.VpcConfig"]
    """<p>The VPC configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoMLSecurityConfig) -> dict:
    out: dict = {}
    if "volume_kms_key_id" in value:
        out["VolumeKmsKeyId"] = value["volume_kms_key_id"]
    if "enable_inter_container_traffic_encryption" in value:
        out["EnableInterContainerTrafficEncryption"] = value[
            "enable_inter_container_traffic_encryption"
        ]
    if "vpc_config" in value:
        import capo_sagemaker.types.vpc_config

        out["VpcConfig"] = capo_sagemaker.types.vpc_config._serialize_aws_json_1_1(
            value["vpc_config"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AutoMLSecurityConfig:
    out: AutoMLSecurityConfig = {}  # type: ignore[typeddict-item]
    if data.get("VolumeKmsKeyId") is not None:
        out["volume_kms_key_id"] = data["VolumeKmsKeyId"]
    if data.get("EnableInterContainerTrafficEncryption") is not None:
        out["enable_inter_container_traffic_encryption"] = data[
            "EnableInterContainerTrafficEncryption"
        ]
    if data.get("VpcConfig") is not None:
        import capo_sagemaker.types.vpc_config

        out["vpc_config"] = capo_sagemaker.types.vpc_config._deserialize_aws_json_1_1(
            data["VpcConfig"]
        )
    return out
