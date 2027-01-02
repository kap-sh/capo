"""Generated from Smithy shape ``com.amazonaws.sagemaker#StudioWebPortalSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.execution_role_session_name_mode
    import capo_sagemaker.types.hidden_app_types_list
    import capo_sagemaker.types.hidden_instance_types_list
    import capo_sagemaker.types.hidden_ml_tools_list
    import capo_sagemaker.types.hidden_sage_maker_image_version_aliases_list
    import capo_sagemaker.types.hidden_space_features_list


class StudioWebPortalSettings(TypedDict, closed=True):
    hidden_ml_tools: NotRequired[
        "capo_sagemaker.types.hidden_ml_tools_list.HiddenMlToolsList"
    ]
    """<p>The machine learning tools that are hidden from the Studio left navigation pane.</p>"""
    hidden_app_types: NotRequired[
        "capo_sagemaker.types.hidden_app_types_list.HiddenAppTypesList"
    ]
    """<p>The <a href="https://docs.aws.amazon.com/sagemaker/latest/dg/studio-updated-apps.html">Applications supported in Studio</a> that are hidden from the Studio left navigation pane.</p>"""
    hidden_instance_types: NotRequired[
        "capo_sagemaker.types.hidden_instance_types_list.HiddenInstanceTypesList"
    ]
    """<p> The instance types you are hiding from the Studio user interface. </p>"""
    hidden_sage_maker_image_version_aliases: NotRequired[
        "capo_sagemaker.types.hidden_sage_maker_image_version_aliases_list.HiddenSageMakerImageVersionAliasesList"
    ]
    """<p> The version aliases you are hiding from the Studio user interface. </p>"""
    execution_role_session_name_mode: NotRequired[
        "capo_sagemaker.types.execution_role_session_name_mode.ExecutionRoleSessionNameMode"
    ]
    """<p>The execution role session name mode. If this value is set to <code>USER_IDENTITY</code>, the session name of the execution role corresponds to the user's identity. For IAM domains, the session name is the IAM session name used to generate the presigned URL. For IAM Identity Center domains, the session name is the username of the associated IAM Identity Center user. If this value is set to <code>STATIC</code> or is not set, the session name defaults to <code>SageMaker</code>.</p>"""
    hidden_space_features: NotRequired[
        "capo_sagemaker.types.hidden_space_features_list.HiddenSpaceFeaturesList"
    ]
    """<p>The space features that are hidden from the Studio user interface. Valid values:</p> <ul> <li> <p> <code>RemoteAccess</code> - Hides the remote access option for a space.</p> </li> <li> <p> <code>QuickStartTemplates</code> - Hides the space templates.</p> </li> <li> <p> <code>SharedSpaceCreation</code> - Hides the option to create shared spaces.</p> </li> </ul> <p>Hiding a feature changes only what Studio displays. It does not restrict the corresponding API operations.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StudioWebPortalSettings) -> dict:
    out: dict = {}
    if "hidden_ml_tools" in value:
        import capo_sagemaker.types.hidden_ml_tools_list

        out["HiddenMlTools"] = (
            capo_sagemaker.types.hidden_ml_tools_list._serialize_aws_json_1_1(
                value["hidden_ml_tools"]
            )
        )
    if "hidden_app_types" in value:
        import capo_sagemaker.types.hidden_app_types_list

        out["HiddenAppTypes"] = (
            capo_sagemaker.types.hidden_app_types_list._serialize_aws_json_1_1(
                value["hidden_app_types"]
            )
        )
    if "hidden_instance_types" in value:
        import capo_sagemaker.types.hidden_instance_types_list

        out["HiddenInstanceTypes"] = (
            capo_sagemaker.types.hidden_instance_types_list._serialize_aws_json_1_1(
                value["hidden_instance_types"]
            )
        )
    if "hidden_sage_maker_image_version_aliases" in value:
        import capo_sagemaker.types.hidden_sage_maker_image_version_aliases_list

        out["HiddenSageMakerImageVersionAliases"] = (
            capo_sagemaker.types.hidden_sage_maker_image_version_aliases_list._serialize_aws_json_1_1(
                value["hidden_sage_maker_image_version_aliases"]
            )
        )
    if "execution_role_session_name_mode" in value:
        import capo_sagemaker.types.execution_role_session_name_mode

        out["ExecutionRoleSessionNameMode"] = (
            capo_sagemaker.types.execution_role_session_name_mode._serialize_aws_json_1_1(
                value["execution_role_session_name_mode"]
            )
        )
    if "hidden_space_features" in value:
        import capo_sagemaker.types.hidden_space_features_list

        out["HiddenSpaceFeatures"] = (
            capo_sagemaker.types.hidden_space_features_list._serialize_aws_json_1_1(
                value["hidden_space_features"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> StudioWebPortalSettings:
    out: StudioWebPortalSettings = {}  # type: ignore[typeddict-item]
    if data.get("HiddenMlTools") is not None:
        import capo_sagemaker.types.hidden_ml_tools_list

        out["hidden_ml_tools"] = (
            capo_sagemaker.types.hidden_ml_tools_list._deserialize_aws_json_1_1(
                data["HiddenMlTools"]
            )
        )
    if data.get("HiddenAppTypes") is not None:
        import capo_sagemaker.types.hidden_app_types_list

        out["hidden_app_types"] = (
            capo_sagemaker.types.hidden_app_types_list._deserialize_aws_json_1_1(
                data["HiddenAppTypes"]
            )
        )
    if data.get("HiddenInstanceTypes") is not None:
        import capo_sagemaker.types.hidden_instance_types_list

        out["hidden_instance_types"] = (
            capo_sagemaker.types.hidden_instance_types_list._deserialize_aws_json_1_1(
                data["HiddenInstanceTypes"]
            )
        )
    if data.get("HiddenSageMakerImageVersionAliases") is not None:
        import capo_sagemaker.types.hidden_sage_maker_image_version_aliases_list

        out["hidden_sage_maker_image_version_aliases"] = (
            capo_sagemaker.types.hidden_sage_maker_image_version_aliases_list._deserialize_aws_json_1_1(
                data["HiddenSageMakerImageVersionAliases"]
            )
        )
    if data.get("ExecutionRoleSessionNameMode") is not None:
        import capo_sagemaker.types.execution_role_session_name_mode

        out["execution_role_session_name_mode"] = (
            capo_sagemaker.types.execution_role_session_name_mode._deserialize_aws_json_1_1(
                data["ExecutionRoleSessionNameMode"]
            )
        )
    if data.get("HiddenSpaceFeatures") is not None:
        import capo_sagemaker.types.hidden_space_features_list

        out["hidden_space_features"] = (
            capo_sagemaker.types.hidden_space_features_list._deserialize_aws_json_1_1(
                data["HiddenSpaceFeatures"]
            )
        )
    return out
