"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppSourceConfigRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_git_hub_source_request
    import capo_amplifygen3.types.app_git_lab_source_request


class AppSourceConfigRequestGitHubSourceMember(TypedDict, closed=True):
    GitHubSource: (
        "capo_amplifygen3.types.app_git_hub_source_request.AppGitHubSourceRequest"
    )


class AppSourceConfigRequestGitLabSourceMember(TypedDict, closed=True):
    GitLabSource: (
        "capo_amplifygen3.types.app_git_lab_source_request.AppGitLabSourceRequest"
    )


AppSourceConfigRequest: TypeAlias = (
    AppSourceConfigRequestGitHubSourceMember
    | AppSourceConfigRequestGitLabSourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AppSourceConfigRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AppSourceConfigRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitHubSource" in value:
        import capo_amplifygen3.types.app_git_hub_source_request

        return {
            "GitHubSource": capo_amplifygen3.types.app_git_hub_source_request._serialize_json(
                value["GitHubSource"]
            )
        }
    elif "GitLabSource" in value:
        import capo_amplifygen3.types.app_git_lab_source_request

        return {
            "GitLabSource": capo_amplifygen3.types.app_git_lab_source_request._serialize_json(
                value["GitLabSource"]
            )
        }
    else:
        raise SerializationError("AppSourceConfigRequest: no variant present")
