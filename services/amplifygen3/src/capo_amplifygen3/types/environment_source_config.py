"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentSourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_git_source


class EnvironmentSourceConfigGitSourceMember(TypedDict, closed=True):
    GitSource: "capo_amplifygen3.types.environment_git_source.EnvironmentGitSource"


EnvironmentSourceConfig: TypeAlias = (
    EnvironmentSourceConfigGitSourceMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentSourceConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EnvironmentSourceConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitSource" in value:
        import capo_amplifygen3.types.environment_git_source

        return {
            "GitSource": capo_amplifygen3.types.environment_git_source.serialize_json(
                value["GitSource"]
            )
        }
    else:
        raise SerializationError("EnvironmentSourceConfig: no variant present")


def deserialize_json(data: dict) -> EnvironmentSourceConfig:
    if data.get("GitSource") is not None:
        import capo_amplifygen3.types.environment_git_source

        return {
            "GitSource": capo_amplifygen3.types.environment_git_source.deserialize_json(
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
