"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentUpdateSourceConfigRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_git_source_request
    import capo_amplifygen3.types.no_source


class EnvironmentUpdateSourceConfigRequestGitSourceMember(TypedDict, closed=True):
    GitSource: "capo_amplifygen3.types.environment_git_source_request.EnvironmentGitSourceRequest"


class EnvironmentUpdateSourceConfigRequestNoSourceMember(TypedDict, closed=True):
    NoSource: "capo_amplifygen3.types.no_source.NoSource"


EnvironmentUpdateSourceConfigRequest: TypeAlias = (
    EnvironmentUpdateSourceConfigRequestGitSourceMember
    | EnvironmentUpdateSourceConfigRequestNoSourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentUpdateSourceConfigRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EnvironmentUpdateSourceConfigRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "GitSource" in value:
        import capo_amplifygen3.types.environment_git_source_request

        return {
            "GitSource": capo_amplifygen3.types.environment_git_source_request._serialize_json(
                value["GitSource"]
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
        raise SerializationError(
            "EnvironmentUpdateSourceConfigRequest: no variant present"
        )
