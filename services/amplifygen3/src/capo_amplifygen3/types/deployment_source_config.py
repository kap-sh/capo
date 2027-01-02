"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentSourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_git_source
    import capo_amplifygen3.types.deployment_manual_upload_source


class DeploymentSourceConfigGitSourceMember(TypedDict, closed=True):
    GitSource: "capo_amplifygen3.types.deployment_git_source.DeploymentGitSource"


class DeploymentSourceConfigManualUploadSourceMember(TypedDict, closed=True):
    ManualUploadSource: "capo_amplifygen3.types.deployment_manual_upload_source.DeploymentManualUploadSource"


DeploymentSourceConfig: TypeAlias = (
    DeploymentSourceConfigGitSourceMember
    | DeploymentSourceConfigManualUploadSourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeploymentSourceConfig:
    if data.get("GitSource") is not None:
        import capo_amplifygen3.types.deployment_git_source

        return {
            "GitSource": capo_amplifygen3.types.deployment_git_source._deserialize_json(
                data["GitSource"]
            )
        }
    elif data.get("ManualUploadSource") is not None:
        import capo_amplifygen3.types.deployment_manual_upload_source

        return {
            "ManualUploadSource": capo_amplifygen3.types.deployment_manual_upload_source._deserialize_json(
                data["ManualUploadSource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DeploymentSourceConfig: no recognized variant key")
