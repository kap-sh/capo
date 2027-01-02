"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateBrowserRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.browser_enterprise_policies
    import capo_bedrock_agentcore_control.types.browser_network_configuration
    import capo_bedrock_agentcore_control.types.browser_signing_config_input
    import capo_bedrock_agentcore_control.types.certificates
    import capo_bedrock_agentcore_control.types.client_token
    import capo_bedrock_agentcore_control.types.description
    import capo_bedrock_agentcore_control.types.recording_config
    import capo_bedrock_agentcore_control.types.role_arn
    import capo_bedrock_agentcore_control.types.sandbox_name
    import capo_bedrock_agentcore_control.types.tags_map
    import capo_bedrock_agentcore_control.types.tools_file_system_configurations


class CreateBrowserRequest(TypedDict, closed=True):
    name: "capo_bedrock_agentcore_control.types.sandbox_name.SandboxName"
    """<p>The name of the browser. The name must be unique within your account.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.description.Description"
    ]
    """<p>The description of the browser.</p>"""
    execution_role_arn: NotRequired[
        "capo_bedrock_agentcore_control.types.role_arn.RoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role that provides permissions for the browser to access Amazon Web Services services.</p>"""
    network_configuration: "capo_bedrock_agentcore_control.types.browser_network_configuration.BrowserNetworkConfiguration"
    """<p>The network configuration for the browser. This configuration specifies the network mode for the browser.</p>"""
    recording: NotRequired[
        "capo_bedrock_agentcore_control.types.recording_config.RecordingConfig"
    ]
    """<p>The recording configuration for the browser. When enabled, browser sessions are recorded and stored in the specified Amazon S3 location.</p>"""
    browser_signing: NotRequired[
        "capo_bedrock_agentcore_control.types.browser_signing_config_input.BrowserSigningConfigInput"
    ]
    """<p>The browser signing configuration that enables cryptographic agent identification using HTTP message signatures for web bot authentication.</p>"""
    enterprise_policies: NotRequired[
        "capo_bedrock_agentcore_control.types.browser_enterprise_policies.BrowserEnterprisePolicies"
    ]
    """<p>A list of enterprise policy files for the browser.</p>"""
    certificates: NotRequired[
        "capo_bedrock_agentcore_control.types.certificates.Certificates"
    ]
    """<p>A list of certificates to install in the browser.</p>"""
    filesystem_configurations: NotRequired[
        "capo_bedrock_agentcore_control.types.tools_file_system_configurations.ToolsFileSystemConfigurations"
    ]
    """<p>The file system configurations to mount into the browser. Use these configurations to mount your own Amazon Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your sessions can then access your data. If you don't specify this field, no file systems are mounted.</p>"""
    client_token: NotRequired[
        "capo_bedrock_agentcore_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock AgentCore ignores the request but does not return an error.</p>"""
    tags: NotRequired["capo_bedrock_agentcore_control.types.tags_map.TagsMap"]
    """<p>A map of tag keys and values to assign to the browser. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBrowserRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "execution_role_arn" in value:
        out["executionRoleArn"] = value["execution_role_arn"]
    import capo_bedrock_agentcore_control.types.browser_network_configuration

    out["networkConfiguration"] = (
        capo_bedrock_agentcore_control.types.browser_network_configuration._serialize_json(
            value["network_configuration"]
        )
    )
    if "recording" in value:
        import capo_bedrock_agentcore_control.types.recording_config

        out["recording"] = (
            capo_bedrock_agentcore_control.types.recording_config._serialize_json(
                value["recording"]
            )
        )
    if "browser_signing" in value:
        import capo_bedrock_agentcore_control.types.browser_signing_config_input

        out["browserSigning"] = (
            capo_bedrock_agentcore_control.types.browser_signing_config_input._serialize_json(
                value["browser_signing"]
            )
        )
    if "enterprise_policies" in value:
        import capo_bedrock_agentcore_control.types.browser_enterprise_policies

        out["enterprisePolicies"] = (
            capo_bedrock_agentcore_control.types.browser_enterprise_policies._serialize_json(
                value["enterprise_policies"]
            )
        )
    if "certificates" in value:
        import capo_bedrock_agentcore_control.types.certificates

        out["certificates"] = (
            capo_bedrock_agentcore_control.types.certificates._serialize_json(
                value["certificates"]
            )
        )
    if "filesystem_configurations" in value:
        import capo_bedrock_agentcore_control.types.tools_file_system_configurations

        out["filesystemConfigurations"] = (
            capo_bedrock_agentcore_control.types.tools_file_system_configurations._serialize_json(
                value["filesystem_configurations"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_bedrock_agentcore_control.types.tags_map

        out["tags"] = capo_bedrock_agentcore_control.types.tags_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateBrowserRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
