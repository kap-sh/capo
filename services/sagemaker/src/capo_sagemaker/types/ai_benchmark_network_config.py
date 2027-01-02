"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIBenchmarkNetworkConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.vpc_config


class AIBenchmarkNetworkConfig(TypedDict, closed=True):
    vpc_config: NotRequired["capo_sagemaker.types.vpc_config.VpcConfig"]
    """<p>The VPC configuration, including security group IDs and subnet IDs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIBenchmarkNetworkConfig) -> dict:
    out: dict = {}
    if "vpc_config" in value:
        import capo_sagemaker.types.vpc_config

        out["VpcConfig"] = capo_sagemaker.types.vpc_config._serialize_aws_json_1_1(
            value["vpc_config"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIBenchmarkNetworkConfig:
    out: AIBenchmarkNetworkConfig = {}  # type: ignore[typeddict-item]
    if data.get("VpcConfig") is not None:
        import capo_sagemaker.types.vpc_config

        out["vpc_config"] = capo_sagemaker.types.vpc_config._deserialize_aws_json_1_1(
            data["VpcConfig"]
        )
    return out
