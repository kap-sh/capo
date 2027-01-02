"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingImageConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.training_repository_access_mode
    import capo_sagemaker.types.training_repository_auth_config


class TrainingImageConfig(TypedDict, closed=True):
    training_repository_access_mode: NotRequired[
        "capo_sagemaker.types.training_repository_access_mode.TrainingRepositoryAccessMode"
    ]
    """<p>The method that your training job will use to gain access to the images in your private Docker registry. For access to an image in a private Docker registry, set to <code>Vpc</code>.</p>"""
    training_repository_auth_config: NotRequired[
        "capo_sagemaker.types.training_repository_auth_config.TrainingRepositoryAuthConfig"
    ]
    """<p>An object containing authentication information for a private Docker registry containing your training images.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingImageConfig) -> dict:
    out: dict = {}
    if "training_repository_access_mode" in value:
        import capo_sagemaker.types.training_repository_access_mode

        out["TrainingRepositoryAccessMode"] = (
            capo_sagemaker.types.training_repository_access_mode._serialize_aws_json_1_1(
                value["training_repository_access_mode"]
            )
        )
    if "training_repository_auth_config" in value:
        import capo_sagemaker.types.training_repository_auth_config

        out["TrainingRepositoryAuthConfig"] = (
            capo_sagemaker.types.training_repository_auth_config._serialize_aws_json_1_1(
                value["training_repository_auth_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TrainingImageConfig:
    out: TrainingImageConfig = {}  # type: ignore[typeddict-item]
    if data.get("TrainingRepositoryAccessMode") is not None:
        import capo_sagemaker.types.training_repository_access_mode

        out["training_repository_access_mode"] = (
            capo_sagemaker.types.training_repository_access_mode._deserialize_aws_json_1_1(
                data["TrainingRepositoryAccessMode"]
            )
        )
    if data.get("TrainingRepositoryAuthConfig") is not None:
        import capo_sagemaker.types.training_repository_auth_config

        out["training_repository_auth_config"] = (
            capo_sagemaker.types.training_repository_auth_config._deserialize_aws_json_1_1(
                data["TrainingRepositoryAuthConfig"]
            )
        )
    return out
