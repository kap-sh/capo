"""Generated from Smithy shape ``com.amazonaws.continuum#ProviderConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_continuum.errors import SerializationError
from capo_continuum.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_continuum.types.git_hub_configuration
    import capo_continuum.types.git_lab_configuration
    import capo_continuum.types.s3_configuration


class ProviderConfigurationGithubMember(TypedDict, closed=True):
    github: "capo_continuum.types.git_hub_configuration.GitHubConfiguration"


class ProviderConfigurationGitlabMember(TypedDict, closed=True):
    gitlab: "capo_continuum.types.git_lab_configuration.GitLabConfiguration"


class ProviderConfigurationS3Member(TypedDict, closed=True):
    s3: "capo_continuum.types.s3_configuration.S3Configuration"


ProviderConfiguration: TypeAlias = (
    ProviderConfigurationGithubMember
    | ProviderConfigurationGitlabMember
    | ProviderConfigurationS3Member
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProviderConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "github" in value:
        import capo_continuum.types.git_hub_configuration

        return {
            "github": capo_continuum.types.git_hub_configuration._serialize_json(
                value["github"]
            )
        }
    elif "gitlab" in value:
        import capo_continuum.types.git_lab_configuration

        return {
            "gitlab": capo_continuum.types.git_lab_configuration._serialize_json(
                value["gitlab"]
            )
        }
    elif "s3" in value:
        import capo_continuum.types.s3_configuration

        return {
            "s3": capo_continuum.types.s3_configuration._serialize_json(value["s3"])
        }
    else:
        raise SerializationError("ProviderConfiguration: no variant present")


def _redact_sensitive(value: ProviderConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "github" in value:
        import capo_continuum.types.git_hub_configuration

        out["github"] = capo_continuum.types.git_hub_configuration._redact_sensitive(
            value["github"]
        )
    if "gitlab" in value:
        import capo_continuum.types.git_lab_configuration

        out["gitlab"] = capo_continuum.types.git_lab_configuration._redact_sensitive(
            value["gitlab"]
        )
    if "s3" in value:
        import capo_continuum.types.s3_configuration

        out["s3"] = capo_continuum.types.s3_configuration._redact_sensitive(value["s3"])
    return out
