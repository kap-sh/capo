"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentSourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_git_source


class EnvironmentSourceConfigGitSourceMember(TypedDict, closed=True):
    GitSource: "capo_amplifygen3.types.environment_git_source.EnvironmentGitSource"


EnvironmentSourceConfig: TypeAlias = (
    EnvironmentSourceConfigGitSourceMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentSourceConfig:
    if data.get("GitSource") is not None:
        import capo_amplifygen3.types.environment_git_source

        return {
            "GitSource": capo_amplifygen3.types.environment_git_source._deserialize_json(
                data["GitSource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EnvironmentSourceConfig: no recognized variant key")
