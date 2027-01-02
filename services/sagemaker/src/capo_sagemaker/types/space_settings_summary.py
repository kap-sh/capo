"""Generated from Smithy shape ``com.amazonaws.sagemaker#SpaceSettingsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_type
    import capo_sagemaker.types.feature_status
    import capo_sagemaker.types.space_storage_settings


class SpaceSettingsSummary(TypedDict, closed=True):
    app_type: NotRequired["capo_sagemaker.types.app_type.AppType"]
    """<p>The type of app created within the space.</p>"""
    remote_access: NotRequired["capo_sagemaker.types.feature_status.FeatureStatus"]
    """<p>A setting that enables or disables remote access for a SageMaker space. When enabled, this allows you to connect to the remote space from your local IDE.</p>"""
    space_storage_settings: NotRequired[
        "capo_sagemaker.types.space_storage_settings.SpaceStorageSettings"
    ]
    """<p>The storage settings for a space.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SpaceSettingsSummary:
    out: SpaceSettingsSummary = {}  # type: ignore[typeddict-item]
    if data.get("AppType") is not None:
        import capo_sagemaker.types.app_type

        out["app_type"] = capo_sagemaker.types.app_type._deserialize_aws_json_1_1(
            data["AppType"]
        )
    if data.get("RemoteAccess") is not None:
        import capo_sagemaker.types.feature_status

        out["remote_access"] = (
            capo_sagemaker.types.feature_status._deserialize_aws_json_1_1(
                data["RemoteAccess"]
            )
        )
    if data.get("SpaceStorageSettings") is not None:
        import capo_sagemaker.types.space_storage_settings

        out["space_storage_settings"] = (
            capo_sagemaker.types.space_storage_settings._deserialize_aws_json_1_1(
                data["SpaceStorageSettings"]
            )
        )
    return out
