"""Generated from Smithy shape ``com.amazonaws.continuum#DestinationTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError
from capo_continuum.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_continuum.types.git_hub_target
    import capo_continuum.types.git_lab_target
    import capo_continuum.types.s3_target


class DestinationTargetS3Member(TypedDict, closed=True):
    s3: "capo_continuum.types.s3_target.S3Target"


class DestinationTargetGithubMember(TypedDict, closed=True):
    github: "capo_continuum.types.git_hub_target.GitHubTarget"


class DestinationTargetGitlabMember(TypedDict, closed=True):
    gitlab: "capo_continuum.types.git_lab_target.GitLabTarget"


DestinationTarget: TypeAlias = (
    DestinationTargetS3Member
    | DestinationTargetGithubMember
    | DestinationTargetGitlabMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DestinationTarget:
    if data.get("s3") is not None:
        import capo_continuum.types.s3_target

        return {"s3": capo_continuum.types.s3_target._deserialize_json(data["s3"])}
    elif data.get("github") is not None:
        import capo_continuum.types.git_hub_target

        return {
            "github": capo_continuum.types.git_hub_target._deserialize_json(
                data["github"]
            )
        }
    elif data.get("gitlab") is not None:
        import capo_continuum.types.git_lab_target

        return {
            "gitlab": capo_continuum.types.git_lab_target._deserialize_json(
                data["gitlab"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DestinationTarget: no recognized variant key")
