"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppUpdateSourceConfigRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_update_git_hub_source_request
    import capo_amplifygen3.types.app_update_git_lab_source_request
    import capo_amplifygen3.types.no_source


class AppUpdateSourceConfigRequestGitHubSourceMember(TypedDict, closed=True):
    GitHubSource: "capo_amplifygen3.types.app_update_git_hub_source_request.AppUpdateGitHubSourceRequest"


class AppUpdateSourceConfigRequestGitLabSourceMember(TypedDict, closed=True):
    GitLabSource: "capo_amplifygen3.types.app_update_git_lab_source_request.AppUpdateGitLabSourceRequest"


class AppUpdateSourceConfigRequestNoSourceMember(TypedDict, closed=True):
    NoSource: "capo_amplifygen3.types.no_source.NoSource"


AppUpdateSourceConfigRequest: TypeAlias = (
    AppUpdateSourceConfigRequestGitHubSourceMember
    | AppUpdateSourceConfigRequestGitLabSourceMember
    | AppUpdateSourceConfigRequestNoSourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AppUpdateSourceConfigRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AppUpdateSourceConfigRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitHubSource" in value:
        import capo_amplifygen3.types.app_update_git_hub_source_request

        return {
            "GitHubSource": capo_amplifygen3.types.app_update_git_hub_source_request._serialize_json(
                value["GitHubSource"]
            )
        }
    elif "GitLabSource" in value:
        import capo_amplifygen3.types.app_update_git_lab_source_request

        return {
            "GitLabSource": capo_amplifygen3.types.app_update_git_lab_source_request._serialize_json(
                value["GitLabSource"]
            )
        }
    elif "NoSource" in value:
        import capo_amplifygen3.types.no_source

        return {
            "NoSource": capo_amplifygen3.types.no_source._serialize_json(
                value["NoSource"]
            )
        }
    else:
        raise SerializationError("AppUpdateSourceConfigRequest: no variant present")
