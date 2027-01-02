"""Generated from Smithy shape ``com.amazonaws.devopsagent#ServiceConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError, SerializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_configuration
    import capo_devops_agent.types.aws_configuration
    import capo_devops_agent.types.azure_configuration
    import capo_devops_agent.types.azure_dev_ops_configuration
    import capo_devops_agent.types.dynatrace_configuration
    import capo_devops_agent.types.event_channel_configuration
    import capo_devops_agent.types.git_hub_configuration
    import capo_devops_agent.types.git_lab_configuration
    import capo_devops_agent.types.mcp_server_configuration
    import capo_devops_agent.types.mcp_server_datadog_configuration
    import capo_devops_agent.types.mcp_server_grafana_configuration
    import capo_devops_agent.types.mcp_server_new_relic_configuration
    import capo_devops_agent.types.mcp_server_sig_v4_configuration
    import capo_devops_agent.types.mcp_server_splunk_configuration
    import capo_devops_agent.types.ms_teams_configuration
    import capo_devops_agent.types.pager_duty_configuration
    import capo_devops_agent.types.release_management_configuration
    import capo_devops_agent.types.remote_agent_configuration
    import capo_devops_agent.types.remote_agent_sig_v4_configuration
    import capo_devops_agent.types.service_now_configuration
    import capo_devops_agent.types.slack_configuration
    import capo_devops_agent.types.source_aws_configuration
    import capo_devops_agent.types.source_aws_org_configuration


class ServiceConfigurationSourceAwsMember(TypedDict, closed=True):
    sourceAws: "capo_devops_agent.types.source_aws_configuration.SourceAwsConfiguration"


class ServiceConfigurationSourceAwsOrgMember(TypedDict, closed=True):
    sourceAwsOrg: (
        "capo_devops_agent.types.source_aws_org_configuration.SourceAwsOrgConfiguration"
    )


class ServiceConfigurationAwsMember(TypedDict, closed=True):
    aws: "capo_devops_agent.types.aws_configuration.AWSConfiguration"


class ServiceConfigurationGithubMember(TypedDict, closed=True):
    github: "capo_devops_agent.types.git_hub_configuration.GitHubConfiguration"


class ServiceConfigurationSlackMember(TypedDict, closed=True):
    slack: "capo_devops_agent.types.slack_configuration.SlackConfiguration"


class ServiceConfigurationDynatraceMember(TypedDict, closed=True):
    dynatrace: "capo_devops_agent.types.dynatrace_configuration.DynatraceConfiguration"


class ServiceConfigurationServicenowMember(TypedDict, closed=True):
    servicenow: (
        "capo_devops_agent.types.service_now_configuration.ServiceNowConfiguration"
    )


class ServiceConfigurationMcpservernewrelicMember(TypedDict, closed=True):
    mcpservernewrelic: "capo_devops_agent.types.mcp_server_new_relic_configuration.MCPServerNewRelicConfiguration"


class ServiceConfigurationMcpserverdatadogMember(TypedDict, closed=True):
    mcpserverdatadog: "capo_devops_agent.types.mcp_server_datadog_configuration.MCPServerDatadogConfiguration"


class ServiceConfigurationMcpserverMember(TypedDict, closed=True):
    mcpserver: "capo_devops_agent.types.mcp_server_configuration.MCPServerConfiguration"


class ServiceConfigurationGitlabMember(TypedDict, closed=True):
    gitlab: "capo_devops_agent.types.git_lab_configuration.GitLabConfiguration"


class ServiceConfigurationMcpserversplunkMember(TypedDict, closed=True):
    mcpserversplunk: "capo_devops_agent.types.mcp_server_splunk_configuration.MCPServerSplunkConfiguration"


class ServiceConfigurationEventChannelMember(TypedDict, closed=True):
    eventChannel: (
        "capo_devops_agent.types.event_channel_configuration.EventChannelConfiguration"
    )


class ServiceConfigurationAzureMember(TypedDict, closed=True):
    azure: "capo_devops_agent.types.azure_configuration.AzureConfiguration"


class ServiceConfigurationAzuredevopsMember(TypedDict, closed=True):
    azuredevops: (
        "capo_devops_agent.types.azure_dev_ops_configuration.AzureDevOpsConfiguration"
    )


class ServiceConfigurationMcpservergrafanaMember(TypedDict, closed=True):
    mcpservergrafana: "capo_devops_agent.types.mcp_server_grafana_configuration.MCPServerGrafanaConfiguration"


class ServiceConfigurationPagerdutyMember(TypedDict, closed=True):
    pagerduty: "capo_devops_agent.types.pager_duty_configuration.PagerDutyConfiguration"


class ServiceConfigurationMcpserversigv4Member(TypedDict, closed=True):
    mcpserversigv4: "capo_devops_agent.types.mcp_server_sig_v4_configuration.MCPServerSigV4Configuration"


class ServiceConfigurationRemoteagentMember(TypedDict, closed=True):
    remoteagent: (
        "capo_devops_agent.types.remote_agent_configuration.RemoteAgentConfiguration"
    )


class ServiceConfigurationRemoteagentsigv4Member(TypedDict, closed=True):
    remoteagentsigv4: "capo_devops_agent.types.remote_agent_sig_v4_configuration.RemoteAgentSigV4Configuration"


class ServiceConfigurationMsteamsMember(TypedDict, closed=True):
    msteams: "capo_devops_agent.types.ms_teams_configuration.MSTeamsConfiguration"


class ServiceConfigurationAgentspaceMember(TypedDict, closed=True):
    agentspace: (
        "capo_devops_agent.types.agent_space_configuration.AgentSpaceConfiguration"
    )


class ServiceConfigurationReleaseManagementMember(TypedDict, closed=True):
    releaseManagement: "capo_devops_agent.types.release_management_configuration.ReleaseManagementConfiguration"


ServiceConfiguration: TypeAlias = (
    ServiceConfigurationSourceAwsMember
    | ServiceConfigurationSourceAwsOrgMember
    | ServiceConfigurationAwsMember
    | ServiceConfigurationGithubMember
    | ServiceConfigurationSlackMember
    | ServiceConfigurationDynatraceMember
    | ServiceConfigurationServicenowMember
    | ServiceConfigurationMcpservernewrelicMember
    | ServiceConfigurationMcpserverdatadogMember
    | ServiceConfigurationMcpserverMember
    | ServiceConfigurationGitlabMember
    | ServiceConfigurationMcpserversplunkMember
    | ServiceConfigurationEventChannelMember
    | ServiceConfigurationAzureMember
    | ServiceConfigurationAzuredevopsMember
    | ServiceConfigurationMcpservergrafanaMember
    | ServiceConfigurationPagerdutyMember
    | ServiceConfigurationMcpserversigv4Member
    | ServiceConfigurationRemoteagentMember
    | ServiceConfigurationRemoteagentsigv4Member
    | ServiceConfigurationMsteamsMember
    | ServiceConfigurationAgentspaceMember
    | ServiceConfigurationReleaseManagementMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ServiceConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sourceAws" in value:
        import capo_devops_agent.types.source_aws_configuration

        return {
            "sourceAws": capo_devops_agent.types.source_aws_configuration._serialize_json(
                value["sourceAws"]
            )
        }
    elif "sourceAwsOrg" in value:
        import capo_devops_agent.types.source_aws_org_configuration

        return {
            "sourceAwsOrg": capo_devops_agent.types.source_aws_org_configuration._serialize_json(
                value["sourceAwsOrg"]
            )
        }
    elif "aws" in value:
        import capo_devops_agent.types.aws_configuration

        return {
            "aws": capo_devops_agent.types.aws_configuration._serialize_json(
                value["aws"]
            )
        }
    elif "github" in value:
        import capo_devops_agent.types.git_hub_configuration

        return {
            "github": capo_devops_agent.types.git_hub_configuration._serialize_json(
                value["github"]
            )
        }
    elif "slack" in value:
        import capo_devops_agent.types.slack_configuration

        return {
            "slack": capo_devops_agent.types.slack_configuration._serialize_json(
                value["slack"]
            )
        }
    elif "dynatrace" in value:
        import capo_devops_agent.types.dynatrace_configuration

        return {
            "dynatrace": capo_devops_agent.types.dynatrace_configuration._serialize_json(
                value["dynatrace"]
            )
        }
    elif "servicenow" in value:
        import capo_devops_agent.types.service_now_configuration

        return {
            "servicenow": capo_devops_agent.types.service_now_configuration._serialize_json(
                value["servicenow"]
            )
        }
    elif "mcpservernewrelic" in value:
        import capo_devops_agent.types.mcp_server_new_relic_configuration

        return {
            "mcpservernewrelic": capo_devops_agent.types.mcp_server_new_relic_configuration._serialize_json(
                value["mcpservernewrelic"]
            )
        }
    elif "mcpserverdatadog" in value:
        import capo_devops_agent.types.mcp_server_datadog_configuration

        return {
            "mcpserverdatadog": capo_devops_agent.types.mcp_server_datadog_configuration._serialize_json(
                value["mcpserverdatadog"]
            )
        }
    elif "mcpserver" in value:
        import capo_devops_agent.types.mcp_server_configuration

        return {
            "mcpserver": capo_devops_agent.types.mcp_server_configuration._serialize_json(
                value["mcpserver"]
            )
        }
    elif "gitlab" in value:
        import capo_devops_agent.types.git_lab_configuration

        return {
            "gitlab": capo_devops_agent.types.git_lab_configuration._serialize_json(
                value["gitlab"]
            )
        }
    elif "mcpserversplunk" in value:
        import capo_devops_agent.types.mcp_server_splunk_configuration

        return {
            "mcpserversplunk": capo_devops_agent.types.mcp_server_splunk_configuration._serialize_json(
                value["mcpserversplunk"]
            )
        }
    elif "eventChannel" in value:
        import capo_devops_agent.types.event_channel_configuration

        return {
            "eventChannel": capo_devops_agent.types.event_channel_configuration._serialize_json(
                value["eventChannel"]
            )
        }
    elif "azure" in value:
        import capo_devops_agent.types.azure_configuration

        return {
            "azure": capo_devops_agent.types.azure_configuration._serialize_json(
                value["azure"]
            )
        }
    elif "azuredevops" in value:
        import capo_devops_agent.types.azure_dev_ops_configuration

        return {
            "azuredevops": capo_devops_agent.types.azure_dev_ops_configuration._serialize_json(
                value["azuredevops"]
            )
        }
    elif "mcpservergrafana" in value:
        import capo_devops_agent.types.mcp_server_grafana_configuration

        return {
            "mcpservergrafana": capo_devops_agent.types.mcp_server_grafana_configuration._serialize_json(
                value["mcpservergrafana"]
            )
        }
    elif "pagerduty" in value:
        import capo_devops_agent.types.pager_duty_configuration

        return {
            "pagerduty": capo_devops_agent.types.pager_duty_configuration._serialize_json(
                value["pagerduty"]
            )
        }
    elif "mcpserversigv4" in value:
        import capo_devops_agent.types.mcp_server_sig_v4_configuration

        return {
            "mcpserversigv4": capo_devops_agent.types.mcp_server_sig_v4_configuration._serialize_json(
                value["mcpserversigv4"]
            )
        }
    elif "remoteagent" in value:
        import capo_devops_agent.types.remote_agent_configuration

        return {
            "remoteagent": capo_devops_agent.types.remote_agent_configuration._serialize_json(
                value["remoteagent"]
            )
        }
    elif "remoteagentsigv4" in value:
        import capo_devops_agent.types.remote_agent_sig_v4_configuration

        return {
            "remoteagentsigv4": capo_devops_agent.types.remote_agent_sig_v4_configuration._serialize_json(
                value["remoteagentsigv4"]
            )
        }
    elif "msteams" in value:
        import capo_devops_agent.types.ms_teams_configuration

        return {
            "msteams": capo_devops_agent.types.ms_teams_configuration._serialize_json(
                value["msteams"]
            )
        }
    elif "agentspace" in value:
        import capo_devops_agent.types.agent_space_configuration

        return {
            "agentspace": capo_devops_agent.types.agent_space_configuration._serialize_json(
                value["agentspace"]
            )
        }
    elif "releaseManagement" in value:
        import capo_devops_agent.types.release_management_configuration

        return {
            "releaseManagement": capo_devops_agent.types.release_management_configuration._serialize_json(
                value["releaseManagement"]
            )
        }
    else:
        raise SerializationError("ServiceConfiguration: no variant present")


def _deserialize_json(data: dict) -> ServiceConfiguration:
    if data.get("sourceAws") is not None:
        import capo_devops_agent.types.source_aws_configuration

        return {
            "sourceAws": capo_devops_agent.types.source_aws_configuration._deserialize_json(
                data["sourceAws"]
            )
        }
    elif data.get("sourceAwsOrg") is not None:
        import capo_devops_agent.types.source_aws_org_configuration

        return {
            "sourceAwsOrg": capo_devops_agent.types.source_aws_org_configuration._deserialize_json(
                data["sourceAwsOrg"]
            )
        }
    elif data.get("aws") is not None:
        import capo_devops_agent.types.aws_configuration

        return {
            "aws": capo_devops_agent.types.aws_configuration._deserialize_json(
                data["aws"]
            )
        }
    elif data.get("github") is not None:
        import capo_devops_agent.types.git_hub_configuration

        return {
            "github": capo_devops_agent.types.git_hub_configuration._deserialize_json(
                data["github"]
            )
        }
    elif data.get("slack") is not None:
        import capo_devops_agent.types.slack_configuration

        return {
            "slack": capo_devops_agent.types.slack_configuration._deserialize_json(
                data["slack"]
            )
        }
    elif data.get("dynatrace") is not None:
        import capo_devops_agent.types.dynatrace_configuration

        return {
            "dynatrace": capo_devops_agent.types.dynatrace_configuration._deserialize_json(
                data["dynatrace"]
            )
        }
    elif data.get("servicenow") is not None:
        import capo_devops_agent.types.service_now_configuration

        return {
            "servicenow": capo_devops_agent.types.service_now_configuration._deserialize_json(
                data["servicenow"]
            )
        }
    elif data.get("mcpservernewrelic") is not None:
        import capo_devops_agent.types.mcp_server_new_relic_configuration

        return {
            "mcpservernewrelic": capo_devops_agent.types.mcp_server_new_relic_configuration._deserialize_json(
                data["mcpservernewrelic"]
            )
        }
    elif data.get("mcpserverdatadog") is not None:
        import capo_devops_agent.types.mcp_server_datadog_configuration

        return {
            "mcpserverdatadog": capo_devops_agent.types.mcp_server_datadog_configuration._deserialize_json(
                data["mcpserverdatadog"]
            )
        }
    elif data.get("mcpserver") is not None:
        import capo_devops_agent.types.mcp_server_configuration

        return {
            "mcpserver": capo_devops_agent.types.mcp_server_configuration._deserialize_json(
                data["mcpserver"]
            )
        }
    elif data.get("gitlab") is not None:
        import capo_devops_agent.types.git_lab_configuration

        return {
            "gitlab": capo_devops_agent.types.git_lab_configuration._deserialize_json(
                data["gitlab"]
            )
        }
    elif data.get("mcpserversplunk") is not None:
        import capo_devops_agent.types.mcp_server_splunk_configuration

        return {
            "mcpserversplunk": capo_devops_agent.types.mcp_server_splunk_configuration._deserialize_json(
                data["mcpserversplunk"]
            )
        }
    elif data.get("eventChannel") is not None:
        import capo_devops_agent.types.event_channel_configuration

        return {
            "eventChannel": capo_devops_agent.types.event_channel_configuration._deserialize_json(
                data["eventChannel"]
            )
        }
    elif data.get("azure") is not None:
        import capo_devops_agent.types.azure_configuration

        return {
            "azure": capo_devops_agent.types.azure_configuration._deserialize_json(
                data["azure"]
            )
        }
    elif data.get("azuredevops") is not None:
        import capo_devops_agent.types.azure_dev_ops_configuration

        return {
            "azuredevops": capo_devops_agent.types.azure_dev_ops_configuration._deserialize_json(
                data["azuredevops"]
            )
        }
    elif data.get("mcpservergrafana") is not None:
        import capo_devops_agent.types.mcp_server_grafana_configuration

        return {
            "mcpservergrafana": capo_devops_agent.types.mcp_server_grafana_configuration._deserialize_json(
                data["mcpservergrafana"]
            )
        }
    elif data.get("pagerduty") is not None:
        import capo_devops_agent.types.pager_duty_configuration

        return {
            "pagerduty": capo_devops_agent.types.pager_duty_configuration._deserialize_json(
                data["pagerduty"]
            )
        }
    elif data.get("mcpserversigv4") is not None:
        import capo_devops_agent.types.mcp_server_sig_v4_configuration

        return {
            "mcpserversigv4": capo_devops_agent.types.mcp_server_sig_v4_configuration._deserialize_json(
                data["mcpserversigv4"]
            )
        }
    elif data.get("remoteagent") is not None:
        import capo_devops_agent.types.remote_agent_configuration

        return {
            "remoteagent": capo_devops_agent.types.remote_agent_configuration._deserialize_json(
                data["remoteagent"]
            )
        }
    elif data.get("remoteagentsigv4") is not None:
        import capo_devops_agent.types.remote_agent_sig_v4_configuration

        return {
            "remoteagentsigv4": capo_devops_agent.types.remote_agent_sig_v4_configuration._deserialize_json(
                data["remoteagentsigv4"]
            )
        }
    elif data.get("msteams") is not None:
        import capo_devops_agent.types.ms_teams_configuration

        return {
            "msteams": capo_devops_agent.types.ms_teams_configuration._deserialize_json(
                data["msteams"]
            )
        }
    elif data.get("agentspace") is not None:
        import capo_devops_agent.types.agent_space_configuration

        return {
            "agentspace": capo_devops_agent.types.agent_space_configuration._deserialize_json(
                data["agentspace"]
            )
        }
    elif data.get("releaseManagement") is not None:
        import capo_devops_agent.types.release_management_configuration

        return {
            "releaseManagement": capo_devops_agent.types.release_management_configuration._deserialize_json(
                data["releaseManagement"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ServiceConfiguration: no recognized variant key")


def _redact_sensitive(value: ServiceConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sourceAwsOrg" in value:
        import capo_devops_agent.types.source_aws_org_configuration

        out["sourceAwsOrg"] = (
            capo_devops_agent.types.source_aws_org_configuration._redact_sensitive(
                value["sourceAwsOrg"]
            )
        )
    if "pagerduty" in value:
        import capo_devops_agent.types.pager_duty_configuration

        out["pagerduty"] = (
            capo_devops_agent.types.pager_duty_configuration._redact_sensitive(
                value["pagerduty"]
            )
        )
    if "agentspace" in value:
        import capo_devops_agent.types.agent_space_configuration

        out["agentspace"] = (
            capo_devops_agent.types.agent_space_configuration._redact_sensitive(
                value["agentspace"]
            )
        )
    return out
