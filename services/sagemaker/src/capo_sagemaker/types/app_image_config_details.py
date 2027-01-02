"""Generated from Smithy shape ``com.amazonaws.sagemaker#AppImageConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_image_config_arn
    import capo_sagemaker.types.app_image_config_name
    import capo_sagemaker.types.code_editor_app_image_config
    import capo_sagemaker.types.jupyter_lab_app_image_config
    import capo_sagemaker.types.kernel_gateway_image_config
    import capo_sagemaker.types.timestamp


class AppImageConfigDetails(TypedDict, closed=True):
    app_image_config_arn: NotRequired[
        "capo_sagemaker.types.app_image_config_arn.AppImageConfigArn"
    ]
    """<p>The ARN of the AppImageConfig.</p>"""
    app_image_config_name: NotRequired[
        "capo_sagemaker.types.app_image_config_name.AppImageConfigName"
    ]
    """<p>The name of the AppImageConfig. Must be unique to your account.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the AppImageConfig was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the AppImageConfig was last modified.</p>"""
    kernel_gateway_image_config: NotRequired[
        "capo_sagemaker.types.kernel_gateway_image_config.KernelGatewayImageConfig"
    ]
    """<p>The configuration for the file system and kernels in the SageMaker AI image.</p>"""
    jupyter_lab_app_image_config: NotRequired[
        "capo_sagemaker.types.jupyter_lab_app_image_config.JupyterLabAppImageConfig"
    ]
    """<p>The configuration for the file system and the runtime, such as the environment variables and entry point.</p>"""
    code_editor_app_image_config: NotRequired[
        "capo_sagemaker.types.code_editor_app_image_config.CodeEditorAppImageConfig"
    ]
    """<p>The configuration for the file system and the runtime, such as the environment variables and entry point.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AppImageConfigDetails:
    out: AppImageConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("AppImageConfigArn") is not None:
        out["app_image_config_arn"] = data["AppImageConfigArn"]
    if data.get("AppImageConfigName") is not None:
        out["app_image_config_name"] = data["AppImageConfigName"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("KernelGatewayImageConfig") is not None:
        import capo_sagemaker.types.kernel_gateway_image_config

        out["kernel_gateway_image_config"] = (
            capo_sagemaker.types.kernel_gateway_image_config._deserialize_aws_json_1_1(
                data["KernelGatewayImageConfig"]
            )
        )
    if data.get("JupyterLabAppImageConfig") is not None:
        import capo_sagemaker.types.jupyter_lab_app_image_config

        out["jupyter_lab_app_image_config"] = (
            capo_sagemaker.types.jupyter_lab_app_image_config._deserialize_aws_json_1_1(
                data["JupyterLabAppImageConfig"]
            )
        )
    if data.get("CodeEditorAppImageConfig") is not None:
        import capo_sagemaker.types.code_editor_app_image_config

        out["code_editor_app_image_config"] = (
            capo_sagemaker.types.code_editor_app_image_config._deserialize_aws_json_1_1(
                data["CodeEditorAppImageConfig"]
            )
        )
    return out
