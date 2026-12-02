"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateAgentRuntimeRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.agent_runtime_artifact
    import capo_bedrock_agentcore_control.types.agent_runtime_name
    import capo_bedrock_agentcore_control.types.allowed_ports
    import capo_bedrock_agentcore_control.types.authorizer_configuration
    import capo_bedrock_agentcore_control.types.capacity_provider_configuration
    import capo_bedrock_agentcore_control.types.client_token
    import capo_bedrock_agentcore_control.types.cpu_configurations
    import capo_bedrock_agentcore_control.types.description
    import capo_bedrock_agentcore_control.types.environment_variables_map
    import capo_bedrock_agentcore_control.types.filesystem_configurations
    import capo_bedrock_agentcore_control.types.lifecycle_configuration
    import capo_bedrock_agentcore_control.types.network_configuration
    import capo_bedrock_agentcore_control.types.platform_version
    import capo_bedrock_agentcore_control.types.protocol_configuration
    import capo_bedrock_agentcore_control.types.request_header_configuration
    import capo_bedrock_agentcore_control.types.resource_configurations
    import capo_bedrock_agentcore_control.types.role_arn
    import capo_bedrock_agentcore_control.types.runtime_hooks_configuration
    import capo_bedrock_agentcore_control.types.tags_map
    import capo_bedrock_agentcore_control.types.workload_identity_template_arn


class CreateAgentRuntimeRequest(TypedDict, closed=True):
    agent_runtime_name: (
        "capo_bedrock_agentcore_control.types.agent_runtime_name.AgentRuntimeName"
    )
    """<p>The name of the AgentCore Runtime.</p>"""
    agent_runtime_artifact: "capo_bedrock_agentcore_control.types.agent_runtime_artifact.AgentRuntimeArtifact"
    """<p>The artifact of the AgentCore Runtime.</p>"""
    role_arn: "capo_bedrock_agentcore_control.types.role_arn.RoleArn"
    """<p>The IAM role ARN that provides permissions for the AgentCore Runtime.</p>"""
    network_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.network_configuration.NetworkConfiguration"
    ]
    """<p>The network configuration for the AgentCore Runtime.</p>"""
    client_token: NotRequired[
        "capo_bedrock_agentcore_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.description.Description"
    ]
    """<p>The description of the AgentCore Runtime.</p>"""
    authorizer_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.authorizer_configuration.AuthorizerConfiguration"
    ]
    """<p>The authorizer configuration for the AgentCore Runtime.</p>"""
    request_header_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.request_header_configuration.RequestHeaderConfiguration"
    ]
    """<p>Configuration for HTTP request headers that will be passed through to the runtime.</p>"""
    protocol_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.protocol_configuration.ProtocolConfiguration"
    ]
    """<p>The protocol configuration for the AgentCore Runtime, including the protocol, port, and path on which the agent server is available.</p>"""
    lifecycle_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.lifecycle_configuration.LifecycleConfiguration"
    ]
    """<p>The life cycle configuration for the AgentCore Runtime.</p>"""
    hooks_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.runtime_hooks_configuration.RuntimeHooksConfiguration"
    ]
    """<p>The lifecycle hooks configuration for the AgentCore Runtime. Use lifecycle hooks to run actions in the agent's container at fixed points in the runtime's lifecycle, such as warming up the agent before sessions are created.</p>"""
    environment_variables: NotRequired[
        "capo_bedrock_agentcore_control.types.environment_variables_map.EnvironmentVariablesMap"
    ]
    """<p>Environment variables to set in the AgentCore Runtime environment.</p>"""
    filesystem_configurations: NotRequired[
        "capo_bedrock_agentcore_control.types.filesystem_configurations.FilesystemConfigurations"
    ]
    """<p>The filesystem configurations to mount into the AgentCore Runtime. Use filesystem configurations to provide persistent storage to your AgentCore Runtime sessions.</p>"""
    capacity_provider_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.capacity_provider_configuration.CapacityProviderConfiguration"
    ]
    """<p>The capacity provider configuration for the AgentCore Runtime. Use a capacity provider to run the AgentCore Runtime on the Instances compute type, which provisions Amazon Web Services managed compute in your account.</p>"""
    cpu_configurations: NotRequired[
        "capo_bedrock_agentcore_control.types.cpu_configurations.CpuConfigurations"
    ]
    """<p>The CPU configurations for the AgentCore Runtime. Defaults to a single ARM64 configuration when omitted. At most one entry is permitted. Immutable after creation. Supported only with Runtime platform version V2.</p>"""
    tags: NotRequired["capo_bedrock_agentcore_control.types.tags_map.TagsMap"]
    """<p>A map of tag keys and values to assign to the agent runtime. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment.</p>"""
    platform_version: NotRequired[
        "capo_bedrock_agentcore_control.types.platform_version.PlatformVersion"
    ]
    """<p>The version of the runtime platform to use for the AgentCore Runtime.</p>"""
    allowed_ports: NotRequired[
        "capo_bedrock_agentcore_control.types.allowed_ports.AllowedPorts"
    ]
    """<p>The additional ports on the AgentCore Runtime that are reachable through the runtime's session URL. Specify one to five non-overlapping entries, each containing either a single port or an inclusive port range. Ports must be between <code>8000</code> and <code>12000</code>, excluding the reserved port <code>8443</code>.</p>"""
    resource_configurations: NotRequired[
        "capo_bedrock_agentcore_control.types.resource_configurations.ResourceConfigurations"
    ]
    """<p>The resource configurations for the AgentCore Runtime, such as the minimum amount of memory to allocate to the runtime. You can specify at most one resource configuration.</p>"""
    workload_identity_template_arn: NotRequired[
        "capo_bedrock_agentcore_control.types.workload_identity_template_arn.WorkloadIdentityTemplateArn"
    ]
    """<p>The Amazon Resource Name (ARN) of a workload identity template that gives the AgentCore Runtime an identity, so that the agent's AWS calls carry that identity. The template must be in your own account or owned by your organization, and you need the <code>iam:PassWorkloadIdentityTemplate</code> permission to pass it. Supported only on a runtime that uses platform version V2 or the Instances compute type. Agent and workload identity is in preview.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAgentRuntimeRequest) -> dict:
    out: dict = {}
    out["agentRuntimeName"] = value["agent_runtime_name"]
    import capo_bedrock_agentcore_control.types.agent_runtime_artifact

    out["agentRuntimeArtifact"] = (
        capo_bedrock_agentcore_control.types.agent_runtime_artifact.serialize_json(
            value["agent_runtime_artifact"]
        )
    )
    out["roleArn"] = value["role_arn"]
    if "network_configuration" in value:
        import capo_bedrock_agentcore_control.types.network_configuration

        out["networkConfiguration"] = (
            capo_bedrock_agentcore_control.types.network_configuration.serialize_json(
                value["network_configuration"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "description" in value:
        out["description"] = value["description"]
    if "authorizer_configuration" in value:
        import capo_bedrock_agentcore_control.types.authorizer_configuration

        out["authorizerConfiguration"] = (
            capo_bedrock_agentcore_control.types.authorizer_configuration.serialize_json(
                value["authorizer_configuration"]
            )
        )
    if "request_header_configuration" in value:
        import capo_bedrock_agentcore_control.types.request_header_configuration

        out["requestHeaderConfiguration"] = (
            capo_bedrock_agentcore_control.types.request_header_configuration.serialize_json(
                value["request_header_configuration"]
            )
        )
    if "protocol_configuration" in value:
        import capo_bedrock_agentcore_control.types.protocol_configuration

        out["protocolConfiguration"] = (
            capo_bedrock_agentcore_control.types.protocol_configuration.serialize_json(
                value["protocol_configuration"]
            )
        )
    if "lifecycle_configuration" in value:
        import capo_bedrock_agentcore_control.types.lifecycle_configuration

        out["lifecycleConfiguration"] = (
            capo_bedrock_agentcore_control.types.lifecycle_configuration.serialize_json(
                value["lifecycle_configuration"]
            )
        )
    if "hooks_configuration" in value:
        import capo_bedrock_agentcore_control.types.runtime_hooks_configuration

        out["hooksConfiguration"] = (
            capo_bedrock_agentcore_control.types.runtime_hooks_configuration.serialize_json(
                value["hooks_configuration"]
            )
        )
    if "environment_variables" in value:
        import capo_bedrock_agentcore_control.types.environment_variables_map

        out["environmentVariables"] = (
            capo_bedrock_agentcore_control.types.environment_variables_map.serialize_json(
                value["environment_variables"]
            )
        )
    if "filesystem_configurations" in value:
        import capo_bedrock_agentcore_control.types.filesystem_configurations

        out["filesystemConfigurations"] = (
            capo_bedrock_agentcore_control.types.filesystem_configurations.serialize_json(
                value["filesystem_configurations"]
            )
        )
    if "capacity_provider_configuration" in value:
        import capo_bedrock_agentcore_control.types.capacity_provider_configuration

        out["capacityProviderConfiguration"] = (
            capo_bedrock_agentcore_control.types.capacity_provider_configuration.serialize_json(
                value["capacity_provider_configuration"]
            )
        )
    if "cpu_configurations" in value:
        import capo_bedrock_agentcore_control.types.cpu_configurations

        out["cpuConfigurations"] = (
            capo_bedrock_agentcore_control.types.cpu_configurations.serialize_json(
                value["cpu_configurations"]
            )
        )
    if "tags" in value:
        import capo_bedrock_agentcore_control.types.tags_map

        out["tags"] = capo_bedrock_agentcore_control.types.tags_map.serialize_json(
            value["tags"]
        )
    if "platform_version" in value:
        out["platformVersion"] = value["platform_version"]
    if "allowed_ports" in value:
        import capo_bedrock_agentcore_control.types.allowed_ports

        out["allowedPorts"] = (
            capo_bedrock_agentcore_control.types.allowed_ports.serialize_json(
                value["allowed_ports"]
            )
        )
    if "resource_configurations" in value:
        import capo_bedrock_agentcore_control.types.resource_configurations

        out["resourceConfigurations"] = (
            capo_bedrock_agentcore_control.types.resource_configurations.serialize_json(
                value["resource_configurations"]
            )
        )
    if "workload_identity_template_arn" in value:
        out["workloadIdentityTemplateArn"] = value["workload_identity_template_arn"]
    return out


def deserialize_json(data: dict) -> CreateAgentRuntimeRequest:
    out: CreateAgentRuntimeRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentRuntimeName") is not None:
        out["agent_runtime_name"] = data["agentRuntimeName"]
    else:
        out["agent_runtime_name"] = ""
    if data.get("agentRuntimeArtifact") is not None:
        import capo_bedrock_agentcore_control.types.agent_runtime_artifact

        out["agent_runtime_artifact"] = (
            capo_bedrock_agentcore_control.types.agent_runtime_artifact.deserialize_json(
                data["agentRuntimeArtifact"]
            )
        )
    else:
        out["agent_runtime_artifact"] = {"$unknown": {"name": ""}}
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    else:
        out["role_arn"] = ""
    if data.get("networkConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.network_configuration

        out["network_configuration"] = (
            capo_bedrock_agentcore_control.types.network_configuration.deserialize_json(
                data["networkConfiguration"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("authorizerConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.authorizer_configuration

        out["authorizer_configuration"] = (
            capo_bedrock_agentcore_control.types.authorizer_configuration.deserialize_json(
                data["authorizerConfiguration"]
            )
        )
    if data.get("requestHeaderConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.request_header_configuration

        out["request_header_configuration"] = (
            capo_bedrock_agentcore_control.types.request_header_configuration.deserialize_json(
                data["requestHeaderConfiguration"]
            )
        )
    if data.get("protocolConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.protocol_configuration

        out["protocol_configuration"] = (
            capo_bedrock_agentcore_control.types.protocol_configuration.deserialize_json(
                data["protocolConfiguration"]
            )
        )
    if data.get("lifecycleConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.lifecycle_configuration

        out["lifecycle_configuration"] = (
            capo_bedrock_agentcore_control.types.lifecycle_configuration.deserialize_json(
                data["lifecycleConfiguration"]
            )
        )
    if data.get("hooksConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.runtime_hooks_configuration

        out["hooks_configuration"] = (
            capo_bedrock_agentcore_control.types.runtime_hooks_configuration.deserialize_json(
                data["hooksConfiguration"]
            )
        )
    if data.get("environmentVariables") is not None:
        import capo_bedrock_agentcore_control.types.environment_variables_map

        out["environment_variables"] = (
            capo_bedrock_agentcore_control.types.environment_variables_map.deserialize_json(
                data["environmentVariables"]
            )
        )
    if data.get("filesystemConfigurations") is not None:
        import capo_bedrock_agentcore_control.types.filesystem_configurations

        out["filesystem_configurations"] = (
            capo_bedrock_agentcore_control.types.filesystem_configurations.deserialize_json(
                data["filesystemConfigurations"]
            )
        )
    if data.get("capacityProviderConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.capacity_provider_configuration

        out["capacity_provider_configuration"] = (
            capo_bedrock_agentcore_control.types.capacity_provider_configuration.deserialize_json(
                data["capacityProviderConfiguration"]
            )
        )
    if data.get("cpuConfigurations") is not None:
        import capo_bedrock_agentcore_control.types.cpu_configurations

        out["cpu_configurations"] = (
            capo_bedrock_agentcore_control.types.cpu_configurations.deserialize_json(
                data["cpuConfigurations"]
            )
        )
    if data.get("tags") is not None:
        import capo_bedrock_agentcore_control.types.tags_map

        out["tags"] = capo_bedrock_agentcore_control.types.tags_map.deserialize_json(
            data["tags"]
        )
    if data.get("platformVersion") is not None:
        out["platform_version"] = data["platformVersion"]
    if data.get("allowedPorts") is not None:
        import capo_bedrock_agentcore_control.types.allowed_ports

        out["allowed_ports"] = (
            capo_bedrock_agentcore_control.types.allowed_ports.deserialize_json(
                data["allowedPorts"]
            )
        )
    if data.get("resourceConfigurations") is not None:
        import capo_bedrock_agentcore_control.types.resource_configurations

        out["resource_configurations"] = (
            capo_bedrock_agentcore_control.types.resource_configurations.deserialize_json(
                data["resourceConfigurations"]
            )
        )
    if data.get("workloadIdentityTemplateArn") is not None:
        out["workload_identity_template_arn"] = data["workloadIdentityTemplateArn"]
    return out


def redact_sensitive(value: CreateAgentRuntimeRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "environment_variables" in value:
        out["environment_variables"] = "*** Sensitive Data Redacted ***"
    return out
