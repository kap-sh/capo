"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentSourceConfigRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_git_source_request


class EnvironmentSourceConfigRequestGitSourceMember(TypedDict, closed=True):
    GitSource: "capo_amplifygen3.types.environment_git_source_request.EnvironmentGitSourceRequest"


EnvironmentSourceConfigRequest: TypeAlias = (
    EnvironmentSourceConfigRequestGitSourceMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentSourceConfigRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EnvironmentSourceConfigRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitSource" in value:
        import capo_amplifygen3.types.environment_git_source_request

        return {
            "GitSource": capo_amplifygen3.types.environment_git_source_request.serialize_json(
                value["GitSource"]
            )
        }
    else:
        raise SerializationError("EnvironmentSourceConfigRequest: no variant present")


def deserialize_json(data: dict) -> EnvironmentSourceConfigRequest:
    if data.get("GitSource") is not None:
        import capo_amplifygen3.types.environment_git_source_request

        return {
            "GitSource": capo_amplifygen3.types.environment_git_source_request.deserialize_json(
                data["GitSource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "EnvironmentSourceConfigRequest: no recognized variant key"
        )
