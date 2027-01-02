"""Generated from Smithy shape ``com.amazonaws.sagemaker#JupyterLabAppSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_lifecycle_management
    import capo_sagemaker.types.code_repositories
    import capo_sagemaker.types.custom_images
    import capo_sagemaker.types.emr_settings
    import capo_sagemaker.types.lifecycle_config_arns
    import capo_sagemaker.types.resource_spec
    import capo_sagemaker.types.studio_lifecycle_config_arn


class JupyterLabAppSettings(TypedDict, closed=True):
    default_resource_spec: NotRequired[
        "capo_sagemaker.types.resource_spec.ResourceSpec"
    ]
    custom_images: NotRequired["capo_sagemaker.types.custom_images.CustomImages"]
    """<p>A list of custom SageMaker images that are configured to run as a JupyterLab app.</p>"""
    lifecycle_config_arns: NotRequired[
        "capo_sagemaker.types.lifecycle_config_arns.LifecycleConfigArns"
    ]
    """<p>The Amazon Resource Name (ARN) of the lifecycle configurations attached to the user profile or domain. To remove a lifecycle config, you must set <code>LifecycleConfigArns</code> to an empty list.</p>"""
    code_repositories: NotRequired[
        "capo_sagemaker.types.code_repositories.CodeRepositories"
    ]
    """<p>A list of Git repositories that SageMaker automatically displays to users for cloning in the JupyterLab application.</p>"""
    app_lifecycle_management: NotRequired[
        "capo_sagemaker.types.app_lifecycle_management.AppLifecycleManagement"
    ]
    """<p>Indicates whether idle shutdown is activated for JupyterLab applications.</p>"""
    emr_settings: NotRequired["capo_sagemaker.types.emr_settings.EmrSettings"]
    """<p>The configuration parameters that specify the IAM roles assumed by the execution role of SageMaker (assumable roles) and the cluster instances or job execution environments (execution roles or runtime roles) to manage and access resources required for running Amazon EMR clusters or Amazon EMR Serverless applications.</p>"""
    built_in_lifecycle_config_arn: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_arn.StudioLifecycleConfigArn"
    ]
    """<p>The lifecycle configuration that runs before the default lifecycle configuration. It can override changes made in the default lifecycle configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JupyterLabAppSettings) -> dict:
    out: dict = {}
    if "default_resource_spec" in value:
        import capo_sagemaker.types.resource_spec

        out["DefaultResourceSpec"] = (
            capo_sagemaker.types.resource_spec._serialize_aws_json_1_1(
                value["default_resource_spec"]
            )
        )
    if "custom_images" in value:
        import capo_sagemaker.types.custom_images

        out["CustomImages"] = (
            capo_sagemaker.types.custom_images._serialize_aws_json_1_1(
                value["custom_images"]
            )
        )
    if "lifecycle_config_arns" in value:
        import capo_sagemaker.types.lifecycle_config_arns

        out["LifecycleConfigArns"] = (
            capo_sagemaker.types.lifecycle_config_arns._serialize_aws_json_1_1(
                value["lifecycle_config_arns"]
            )
        )
    if "code_repositories" in value:
        import capo_sagemaker.types.code_repositories

        out["CodeRepositories"] = (
            capo_sagemaker.types.code_repositories._serialize_aws_json_1_1(
                value["code_repositories"]
            )
        )
    if "app_lifecycle_management" in value:
        import capo_sagemaker.types.app_lifecycle_management

        out["AppLifecycleManagement"] = (
            capo_sagemaker.types.app_lifecycle_management._serialize_aws_json_1_1(
                value["app_lifecycle_management"]
            )
        )
    if "emr_settings" in value:
        import capo_sagemaker.types.emr_settings

        out["EmrSettings"] = capo_sagemaker.types.emr_settings._serialize_aws_json_1_1(
            value["emr_settings"]
        )
    if "built_in_lifecycle_config_arn" in value:
        out["BuiltInLifecycleConfigArn"] = value["built_in_lifecycle_config_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> JupyterLabAppSettings:
    out: JupyterLabAppSettings = {}  # type: ignore[typeddict-item]
    if data.get("DefaultResourceSpec") is not None:
        import capo_sagemaker.types.resource_spec

        out["default_resource_spec"] = (
            capo_sagemaker.types.resource_spec._deserialize_aws_json_1_1(
                data["DefaultResourceSpec"]
            )
        )
    if data.get("CustomImages") is not None:
        import capo_sagemaker.types.custom_images

        out["custom_images"] = (
            capo_sagemaker.types.custom_images._deserialize_aws_json_1_1(
                data["CustomImages"]
            )
        )
    if data.get("LifecycleConfigArns") is not None:
        import capo_sagemaker.types.lifecycle_config_arns

        out["lifecycle_config_arns"] = (
            capo_sagemaker.types.lifecycle_config_arns._deserialize_aws_json_1_1(
                data["LifecycleConfigArns"]
            )
        )
    if data.get("CodeRepositories") is not None:
        import capo_sagemaker.types.code_repositories

        out["code_repositories"] = (
            capo_sagemaker.types.code_repositories._deserialize_aws_json_1_1(
                data["CodeRepositories"]
            )
        )
    if data.get("AppLifecycleManagement") is not None:
        import capo_sagemaker.types.app_lifecycle_management

        out["app_lifecycle_management"] = (
            capo_sagemaker.types.app_lifecycle_management._deserialize_aws_json_1_1(
                data["AppLifecycleManagement"]
            )
        )
    if data.get("EmrSettings") is not None:
        import capo_sagemaker.types.emr_settings

        out["emr_settings"] = (
            capo_sagemaker.types.emr_settings._deserialize_aws_json_1_1(
                data["EmrSettings"]
            )
        )
    if data.get("BuiltInLifecycleConfigArn") is not None:
        out["built_in_lifecycle_config_arn"] = data["BuiltInLifecycleConfigArn"]
    return out
