"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentSourceConfigRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_git_source_request
    import capo_amplifygen3.types.deployment_manual_upload_source_request


class DeploymentSourceConfigRequestGitSourceMember(TypedDict, closed=True):
    GitSource: "capo_amplifygen3.types.deployment_git_source_request.DeploymentGitSourceRequest"


class DeploymentSourceConfigRequestManualUploadSourceMember(TypedDict, closed=True):
    ManualUploadSource: "capo_amplifygen3.types.deployment_manual_upload_source_request.DeploymentManualUploadSourceRequest"


DeploymentSourceConfigRequest: TypeAlias = (
    DeploymentSourceConfigRequestGitSourceMember
    | DeploymentSourceConfigRequestManualUploadSourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentSourceConfigRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DeploymentSourceConfigRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitSource" in value:
        import capo_amplifygen3.types.deployment_git_source_request

        return {
            "GitSource": capo_amplifygen3.types.deployment_git_source_request._serialize_json(
                value["GitSource"]
            )
        }
    elif "ManualUploadSource" in value:
        import capo_amplifygen3.types.deployment_manual_upload_source_request

        return {
            "ManualUploadSource": capo_amplifygen3.types.deployment_manual_upload_source_request._serialize_json(
                value["ManualUploadSource"]
            )
        }
    else:
        raise SerializationError("DeploymentSourceConfigRequest: no variant present")
