"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateAppImageConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_image_config_name
    import capo_sagemaker.types.code_editor_app_image_config
    import capo_sagemaker.types.jupyter_lab_app_image_config
    import capo_sagemaker.types.kernel_gateway_image_config


class UpdateAppImageConfigRequest(TypedDict, closed=True):
    app_image_config_name: NotRequired[
        "capo_sagemaker.types.app_image_config_name.AppImageConfigName"
    ]
    """<p>The name of the AppImageConfig to update.</p>"""
    kernel_gateway_image_config: NotRequired[
        "capo_sagemaker.types.kernel_gateway_image_config.KernelGatewayImageConfig"
    ]
    """<p>The new KernelGateway app to run on the image.</p>"""
    jupyter_lab_app_image_config: NotRequired[
        "capo_sagemaker.types.jupyter_lab_app_image_config.JupyterLabAppImageConfig"
    ]
    """<p>The JupyterLab app running on the image.</p>"""
    code_editor_app_image_config: NotRequired[
        "capo_sagemaker.types.code_editor_app_image_config.CodeEditorAppImageConfig"
    ]
    """<p>The Code Editor app running on the image.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateAppImageConfigRequest) -> dict:
    out: dict = {}
    if "app_image_config_name" in value:
        out["AppImageConfigName"] = value["app_image_config_name"]
    if "kernel_gateway_image_config" in value:
        import capo_sagemaker.types.kernel_gateway_image_config

        out["KernelGatewayImageConfig"] = (
            capo_sagemaker.types.kernel_gateway_image_config._serialize_aws_json_1_1(
                value["kernel_gateway_image_config"]
            )
        )
    if "jupyter_lab_app_image_config" in value:
        import capo_sagemaker.types.jupyter_lab_app_image_config

        out["JupyterLabAppImageConfig"] = (
            capo_sagemaker.types.jupyter_lab_app_image_config._serialize_aws_json_1_1(
                value["jupyter_lab_app_image_config"]
            )
        )
    if "code_editor_app_image_config" in value:
        import capo_sagemaker.types.code_editor_app_image_config

        out["CodeEditorAppImageConfig"] = (
            capo_sagemaker.types.code_editor_app_image_config._serialize_aws_json_1_1(
                value["code_editor_app_image_config"]
            )
        )
    return out
