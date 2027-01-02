"""Generated from Smithy shape ``com.amazonaws.sagemaker#EnvironmentConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.f_sx_lustre_config


class EnvironmentConfig(TypedDict, closed=True):
    f_sx_lustre_config: NotRequired[
        "capo_sagemaker.types.f_sx_lustre_config.FSxLustreConfig"
    ]
    """<p>Configuration settings for an Amazon FSx for Lustre file system to be used with the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EnvironmentConfig) -> dict:
    out: dict = {}
    if "f_sx_lustre_config" in value:
        import capo_sagemaker.types.f_sx_lustre_config

        out["FSxLustreConfig"] = (
            capo_sagemaker.types.f_sx_lustre_config._serialize_aws_json_1_1(
                value["f_sx_lustre_config"]
            )
        )
    return out
