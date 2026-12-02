"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppSourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_git_hub_source
    import capo_amplifygen3.types.app_git_lab_source


class AppSourceConfigGitHubSourceMember(TypedDict, closed=True):
    GitHubSource: "capo_amplifygen3.types.app_git_hub_source.AppGitHubSource"


class AppSourceConfigGitLabSourceMember(TypedDict, closed=True):
    GitLabSource: "capo_amplifygen3.types.app_git_lab_source.AppGitLabSource"


AppSourceConfig: TypeAlias = (
    AppSourceConfigGitHubSourceMember
    | AppSourceConfigGitLabSourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: AppSourceConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AppSourceConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitHubSource" in value:
        import capo_amplifygen3.types.app_git_hub_source

        return {
            "GitHubSource": capo_amplifygen3.types.app_git_hub_source.serialize_json(
                value["GitHubSource"]
            )
        }
    elif "GitLabSource" in value:
        import capo_amplifygen3.types.app_git_lab_source

        return {
            "GitLabSource": capo_amplifygen3.types.app_git_lab_source.serialize_json(
                value["GitLabSource"]
            )
        }
    else:
        raise SerializationError("AppSourceConfig: no variant present")


def deserialize_json(data: dict) -> AppSourceConfig:
    if data.get("GitHubSource") is not None:
        import capo_amplifygen3.types.app_git_hub_source

        return {
            "GitHubSource": capo_amplifygen3.types.app_git_hub_source.deserialize_json(
                data["GitHubSource"]
            )
        }
    elif data.get("GitLabSource") is not None:
        import capo_amplifygen3.types.app_git_lab_source

        return {
            "GitLabSource": capo_amplifygen3.types.app_git_lab_source.deserialize_json(
                data["GitLabSource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AppSourceConfig: no recognized variant key")
