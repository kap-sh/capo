"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.branch_arn
    import capo_amplifygen3.types.deployment_source_config_request
    import capo_amplifygen3.types.description
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.publishable_key_action
    import capo_amplifygen3.types.tag_map


class CreateDeploymentRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.deployment_source_config_request.DeploymentSourceConfigRequest"
    ]
    """<p>The source to deploy.</p>"""
    description: NotRequired["capo_amplifygen3.types.description.Description"]
    """<p>The description of the deployment.</p>"""
    tags: NotRequired["capo_amplifygen3.types.tag_map.TagMap"]
    """<p>The tags to apply to the resource.</p>"""
    branch_arn: NotRequired["capo_amplifygen3.types.branch_arn.BranchArn"]
    """<p>The Amazon Resource Name (ARN) of the branch to deploy to. This applies only to an app with a backend. The branch must belong to the same app and environment. In the Production environment, it must be the production branch. If you omit this, Amplify chooses the branch and creates it if it doesn't exist.</p>"""
    publishable_key_action: NotRequired[
        "capo_amplifygen3.types.publishable_key_action.PublishableKeyAction"
    ]
    """<p>Specifies what the deployment does with the branch's publishable key, for an app with a backend. CREATE_NEW creates a new key that this deployment and later deployments use. The previous key stays active until you revoke it with RevokeApiKey. REUSE, the default, uses the branch's current key.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDeploymentRequest) -> dict:
    out: dict = {}
    if "source_config" in value:
        import capo_amplifygen3.types.deployment_source_config_request

        out["SourceConfig"] = (
            capo_amplifygen3.types.deployment_source_config_request.serialize_json(
                value["source_config"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map.serialize_json(value["tags"])
    if "branch_arn" in value:
        out["BranchArn"] = value["branch_arn"]
    if "publishable_key_action" in value:
        import capo_amplifygen3.types.publishable_key_action

        out["PublishableKeyAction"] = (
            capo_amplifygen3.types.publishable_key_action.serialize_json(
                value["publishable_key_action"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateDeploymentRequest:
    out: CreateDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.deployment_source_config_request

        out["source_config"] = (
            capo_amplifygen3.types.deployment_source_config_request.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_amplifygen3.types.tag_map

        out["tags"] = capo_amplifygen3.types.tag_map.deserialize_json(data["Tags"])
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    if data.get("PublishableKeyAction") is not None:
        import capo_amplifygen3.types.publishable_key_action

        out["publishable_key_action"] = (
            capo_amplifygen3.types.publishable_key_action.deserialize_json(
                data["PublishableKeyAction"]
            )
        )
    return out
