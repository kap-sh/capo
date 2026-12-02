"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppSourceConfigRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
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
def serialize_json(value: AppSourceConfigRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AppSourceConfigRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitHubSource" in value:
        import capo_amplifygen3.types.app_git_hub_source_request

        return {
            "GitHubSource": capo_amplifygen3.types.app_git_hub_source_request.serialize_json(
                value["GitHubSource"]
            )
        }
    elif "GitLabSource" in value:
        import capo_amplifygen3.types.app_git_lab_source_request

        return {
            "GitLabSource": capo_amplifygen3.types.app_git_lab_source_request.serialize_json(
                value["GitLabSource"]
            )
        }
    else:
        raise SerializationError("AppSourceConfigRequest: no variant present")


def deserialize_json(data: dict) -> AppSourceConfigRequest:
    if data.get("GitHubSource") is not None:
        import capo_amplifygen3.types.app_git_hub_source_request

        return {
            "GitHubSource": capo_amplifygen3.types.app_git_hub_source_request.deserialize_json(
                data["GitHubSource"]
            )
        }
    elif data.get("GitLabSource") is not None:
        import capo_amplifygen3.types.app_git_lab_source_request

        return {
            "GitLabSource": capo_amplifygen3.types.app_git_lab_source_request.deserialize_json(
                data["GitLabSource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AppSourceConfigRequest: no recognized variant key")
