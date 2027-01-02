"""Generated from Smithy shape ``com.amazonaws.securityagent#ProviderResourceCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityagent.errors import DeserializationError, SerializationError
from capo_securityagent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityagent.types.azure_dev_ops_resource_capabilities
    import capo_securityagent.types.bitbucket_resource_capabilities
    import capo_securityagent.types.confluence_resource_capabilities
    import capo_securityagent.types.git_hub_resource_capabilities
    import capo_securityagent.types.git_lab_resource_capabilities
    import capo_securityagent.types.jira_resource_capabilities


class ProviderResourceCapabilitiesGithubMember(TypedDict, closed=True):
    github: "capo_securityagent.types.git_hub_resource_capabilities.GitHubResourceCapabilities"


class ProviderResourceCapabilitiesGitlabMember(TypedDict, closed=True):
    gitlab: "capo_securityagent.types.git_lab_resource_capabilities.GitLabResourceCapabilities"


class ProviderResourceCapabilitiesBitbucketMember(TypedDict, closed=True):
    bitbucket: "capo_securityagent.types.bitbucket_resource_capabilities.BitbucketResourceCapabilities"


class ProviderResourceCapabilitiesConfluenceMember(TypedDict, closed=True):
    confluence: "capo_securityagent.types.confluence_resource_capabilities.ConfluenceResourceCapabilities"


class ProviderResourceCapabilitiesAzureDevOpsMember(TypedDict, closed=True):
    azureDevOps: "capo_securityagent.types.azure_dev_ops_resource_capabilities.AzureDevOpsResourceCapabilities"


class ProviderResourceCapabilitiesJiraMember(TypedDict, closed=True):
    jira: "capo_securityagent.types.jira_resource_capabilities.JiraResourceCapabilities"


ProviderResourceCapabilities: TypeAlias = (
    ProviderResourceCapabilitiesGithubMember
    | ProviderResourceCapabilitiesGitlabMember
    | ProviderResourceCapabilitiesBitbucketMember
    | ProviderResourceCapabilitiesConfluenceMember
    | ProviderResourceCapabilitiesAzureDevOpsMember
    | ProviderResourceCapabilitiesJiraMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderResourceCapabilities) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProviderResourceCapabilities: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "github" in value:
        import capo_securityagent.types.git_hub_resource_capabilities

        return {
            "github": capo_securityagent.types.git_hub_resource_capabilities._serialize_json(
                value["github"]
            )
        }
    elif "gitlab" in value:
        import capo_securityagent.types.git_lab_resource_capabilities

        return {
            "gitlab": capo_securityagent.types.git_lab_resource_capabilities._serialize_json(
                value["gitlab"]
            )
        }
    elif "bitbucket" in value:
        import capo_securityagent.types.bitbucket_resource_capabilities

        return {
            "bitbucket": capo_securityagent.types.bitbucket_resource_capabilities._serialize_json(
                value["bitbucket"]
            )
        }
    elif "confluence" in value:
        import capo_securityagent.types.confluence_resource_capabilities

        return {
            "confluence": capo_securityagent.types.confluence_resource_capabilities._serialize_json(
                value["confluence"]
            )
        }
    elif "azureDevOps" in value:
        import capo_securityagent.types.azure_dev_ops_resource_capabilities

        return {
            "azureDevOps": capo_securityagent.types.azure_dev_ops_resource_capabilities._serialize_json(
                value["azureDevOps"]
            )
        }
    elif "jira" in value:
        import capo_securityagent.types.jira_resource_capabilities

        return {
            "jira": capo_securityagent.types.jira_resource_capabilities._serialize_json(
                value["jira"]
            )
        }
    else:
        raise SerializationError("ProviderResourceCapabilities: no variant present")


def _deserialize_json(data: dict) -> ProviderResourceCapabilities:
    if data.get("github") is not None:
        import capo_securityagent.types.git_hub_resource_capabilities

        return {
            "github": capo_securityagent.types.git_hub_resource_capabilities._deserialize_json(
                data["github"]
            )
        }
    elif data.get("gitlab") is not None:
        import capo_securityagent.types.git_lab_resource_capabilities

        return {
            "gitlab": capo_securityagent.types.git_lab_resource_capabilities._deserialize_json(
                data["gitlab"]
            )
        }
    elif data.get("bitbucket") is not None:
        import capo_securityagent.types.bitbucket_resource_capabilities

        return {
            "bitbucket": capo_securityagent.types.bitbucket_resource_capabilities._deserialize_json(
                data["bitbucket"]
            )
        }
    elif data.get("confluence") is not None:
        import capo_securityagent.types.confluence_resource_capabilities

        return {
            "confluence": capo_securityagent.types.confluence_resource_capabilities._deserialize_json(
                data["confluence"]
            )
        }
    elif data.get("azureDevOps") is not None:
        import capo_securityagent.types.azure_dev_ops_resource_capabilities

        return {
            "azureDevOps": capo_securityagent.types.azure_dev_ops_resource_capabilities._deserialize_json(
                data["azureDevOps"]
            )
        }
    elif data.get("jira") is not None:
        import capo_securityagent.types.jira_resource_capabilities

        return {
            "jira": capo_securityagent.types.jira_resource_capabilities._deserialize_json(
                data["jira"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ProviderResourceCapabilities: no recognized variant key"
        )
