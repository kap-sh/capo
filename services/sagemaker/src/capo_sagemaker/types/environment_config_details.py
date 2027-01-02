"""Generated from Smithy shape ``com.amazonaws.sagemaker#EnvironmentConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.f_sx_lustre_config
    import capo_sagemaker.types.s3_uri


class EnvironmentConfigDetails(TypedDict, closed=True):
    f_sx_lustre_config: NotRequired[
        "capo_sagemaker.types.f_sx_lustre_config.FSxLustreConfig"
    ]
    """<p>Configuration settings for an Amazon FSx for Lustre file system to be used with the cluster.</p>"""
    s3_output_path: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 path where output data from the restricted instance group (RIG) environment will be stored.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnvironmentConfigDetails:
    out: EnvironmentConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("FSxLustreConfig") is not None:
        import capo_sagemaker.types.f_sx_lustre_config

        out["f_sx_lustre_config"] = (
            capo_sagemaker.types.f_sx_lustre_config._deserialize_aws_json_1_1(
                data["FSxLustreConfig"]
            )
        )
    if data.get("S3OutputPath") is not None:
        out["s3_output_path"] = data["S3OutputPath"]
    return out
