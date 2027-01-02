"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContainerConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.custom_image_container_arguments
    import capo_sagemaker.types.custom_image_container_entrypoint
    import capo_sagemaker.types.custom_image_container_environment_variables


class ContainerConfig(TypedDict, closed=True):
    container_arguments: NotRequired[
        "capo_sagemaker.types.custom_image_container_arguments.CustomImageContainerArguments"
    ]
    """<p>The arguments for the container when you're running the application.</p>"""
    container_entrypoint: NotRequired[
        "capo_sagemaker.types.custom_image_container_entrypoint.CustomImageContainerEntrypoint"
    ]
    """<p>The entrypoint used to run the application in the container.</p>"""
    container_environment_variables: NotRequired[
        "capo_sagemaker.types.custom_image_container_environment_variables.CustomImageContainerEnvironmentVariables"
    ]
    """<p>The environment variables to set in the container</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainerConfig) -> dict:
    out: dict = {}
    if "container_arguments" in value:
        import capo_sagemaker.types.custom_image_container_arguments

        out["ContainerArguments"] = (
            capo_sagemaker.types.custom_image_container_arguments._serialize_aws_json_1_1(
                value["container_arguments"]
            )
        )
    if "container_entrypoint" in value:
        import capo_sagemaker.types.custom_image_container_entrypoint

        out["ContainerEntrypoint"] = (
            capo_sagemaker.types.custom_image_container_entrypoint._serialize_aws_json_1_1(
                value["container_entrypoint"]
            )
        )
    if "container_environment_variables" in value:
        import capo_sagemaker.types.custom_image_container_environment_variables

        out["ContainerEnvironmentVariables"] = (
            capo_sagemaker.types.custom_image_container_environment_variables._serialize_aws_json_1_1(
                value["container_environment_variables"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ContainerConfig:
    out: ContainerConfig = {}  # type: ignore[typeddict-item]
    if data.get("ContainerArguments") is not None:
        import capo_sagemaker.types.custom_image_container_arguments

        out["container_arguments"] = (
            capo_sagemaker.types.custom_image_container_arguments._deserialize_aws_json_1_1(
                data["ContainerArguments"]
            )
        )
    if data.get("ContainerEntrypoint") is not None:
        import capo_sagemaker.types.custom_image_container_entrypoint

        out["container_entrypoint"] = (
            capo_sagemaker.types.custom_image_container_entrypoint._deserialize_aws_json_1_1(
                data["ContainerEntrypoint"]
            )
        )
    if data.get("ContainerEnvironmentVariables") is not None:
        import capo_sagemaker.types.custom_image_container_environment_variables

        out["container_environment_variables"] = (
            capo_sagemaker.types.custom_image_container_environment_variables._deserialize_aws_json_1_1(
                data["ContainerEnvironmentVariables"]
            )
        )
    return out
