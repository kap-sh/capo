"""Generated from Smithy shape ``com.amazonaws.appstream#Stack``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.access_endpoint_list
    import capo_appstream.types.agent_access_config
    import capo_appstream.types.application_settings_response
    import capo_appstream.types.arn
    import capo_appstream.types.content_redirection
    import capo_appstream.types.embed_host_domains
    import capo_appstream.types.feedback_url
    import capo_appstream.types.network_optimizer_configuration
    import capo_appstream.types.redirect_url
    import capo_appstream.types.stack_errors
    import capo_appstream.types.storage_connector_authentication
    import capo_appstream.types.storage_connector_list
    import capo_appstream.types.streaming_experience_settings
    import capo_appstream.types.string
    import capo_appstream.types.timestamp
    import capo_appstream.types.user_setting_list
    import capo_appstream.types.web_authn_redirection


class Stack(TypedDict, closed=True):
    arn: NotRequired["capo_appstream.types.arn.Arn"]
    """<p>The ARN of the stack.</p>"""
    name: NotRequired["capo_appstream.types.string.String"]
    """<p>The name of the stack.</p>"""
    description: NotRequired["capo_appstream.types.string.String"]
    """<p>The description to display.</p>"""
    display_name: NotRequired["capo_appstream.types.string.String"]
    """<p>The stack name to display.</p>"""
    created_time: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time the stack was created.</p>"""
    storage_connectors: NotRequired[
        "capo_appstream.types.storage_connector_list.StorageConnectorList"
    ]
    """<p>The storage connectors to enable.</p>"""
    redirect_url: NotRequired["capo_appstream.types.redirect_url.RedirectURL"]
    """<p>The URL that users are redirected to after their streaming session ends.</p>"""
    feedback_url: NotRequired["capo_appstream.types.feedback_url.FeedbackURL"]
    """<p>The URL that users are redirected to after they click the Send Feedback link. If no URL is specified, no Send Feedback link is displayed.</p>"""
    stack_errors: NotRequired["capo_appstream.types.stack_errors.StackErrors"]
    """<p>The errors for the stack.</p>"""
    user_settings: NotRequired["capo_appstream.types.user_setting_list.UserSettingList"]
    """<p>The actions that are enabled or disabled for users during their streaming sessions. By default these actions are enabled.</p>"""
    application_settings: NotRequired[
        "capo_appstream.types.application_settings_response.ApplicationSettingsResponse"
    ]
    """<p>The persistent application settings for users of the stack.</p>"""
    access_endpoints: NotRequired[
        "capo_appstream.types.access_endpoint_list.AccessEndpointList"
    ]
    """<p>The list of virtual private cloud (VPC) interface endpoint objects. Users of the stack can connect to WorkSpaces Applications only through the specified endpoints. </p>"""
    embed_host_domains: NotRequired[
        "capo_appstream.types.embed_host_domains.EmbedHostDomains"
    ]
    """<p>The domains where WorkSpaces Applications streaming sessions can be embedded in an iframe. You must approve the domains that you want to host embedded WorkSpaces Applications streaming sessions.</p>"""
    streaming_experience_settings: NotRequired[
        "capo_appstream.types.streaming_experience_settings.StreamingExperienceSettings"
    ]
    """<p>The streaming protocol you want your stack to prefer. This can be UDP or TCP. Currently, UDP is only supported in the Windows native client.</p>"""
    content_redirection: NotRequired[
        "capo_appstream.types.content_redirection.ContentRedirection"
    ]
    """<p>Configuration for bidirectional URL redirection between the streaming session and the local client. Use HostToClient to redirect URLs from the remote desktop to the local browser.</p>"""
    web_authn_redirection: NotRequired[
        "capo_appstream.types.web_authn_redirection.WebAuthnRedirection"
    ]
    """<p>Configuration for WebAuthn redirection between the streaming session and the user's local device. Use ProcessCompatibilityList to specify which processes can use WebAuthn redirection on Windows fleets.</p>"""
    agent_access_config: NotRequired[
        "capo_appstream.types.agent_access_config.AgentAccessConfig"
    ]
    """<p>The agent access configuration of the stack, if agent access is enabled.</p>"""
    storage_connector_authentication: NotRequired[
        "capo_appstream.types.storage_connector_authentication.StorageConnectorAuthentication"
    ]
    """<p>Indicates whether users' cloud storage authentication persists across streaming sessions. When this attribute is FORCE_REAUTHENTICATION, WorkSpaces Applications removes the stored authentication for the stack's OneDrive and Google Drive connectors when a user's session ends. The user links their cloud storage again on their next session. The default is REUSE_CREDENTIALS.</p>"""
    network_optimizer_configuration: NotRequired[
        "capo_appstream.types.network_optimizer_configuration.NetworkOptimizerConfiguration"
    ]
    """<p>The network optimization configuration of the stack. This value is returned only if network optimization is configured for the stack. If it isn't returned, the AWS default applies.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Stack:
    out: Stack = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    if data.get("StorageConnectors") is not None:
        import capo_appstream.types.storage_connector_list

        out["storage_connectors"] = (
            capo_appstream.types.storage_connector_list._deserialize_aws_json_1_1(
                data["StorageConnectors"]
            )
        )
    if data.get("RedirectURL") is not None:
        out["redirect_url"] = data["RedirectURL"]
    if data.get("FeedbackURL") is not None:
        out["feedback_url"] = data["FeedbackURL"]
    if data.get("StackErrors") is not None:
        import capo_appstream.types.stack_errors

        out["stack_errors"] = (
            capo_appstream.types.stack_errors._deserialize_aws_json_1_1(
                data["StackErrors"]
            )
        )
    if data.get("UserSettings") is not None:
        import capo_appstream.types.user_setting_list

        out["user_settings"] = (
            capo_appstream.types.user_setting_list._deserialize_aws_json_1_1(
                data["UserSettings"]
            )
        )
    if data.get("ApplicationSettings") is not None:
        import capo_appstream.types.application_settings_response

        out["application_settings"] = (
            capo_appstream.types.application_settings_response._deserialize_aws_json_1_1(
                data["ApplicationSettings"]
            )
        )
    if data.get("AccessEndpoints") is not None:
        import capo_appstream.types.access_endpoint_list

        out["access_endpoints"] = (
            capo_appstream.types.access_endpoint_list._deserialize_aws_json_1_1(
                data["AccessEndpoints"]
            )
        )
    if data.get("EmbedHostDomains") is not None:
        import capo_appstream.types.embed_host_domains

        out["embed_host_domains"] = (
            capo_appstream.types.embed_host_domains._deserialize_aws_json_1_1(
                data["EmbedHostDomains"]
            )
        )
    if data.get("StreamingExperienceSettings") is not None:
        import capo_appstream.types.streaming_experience_settings

        out["streaming_experience_settings"] = (
            capo_appstream.types.streaming_experience_settings._deserialize_aws_json_1_1(
                data["StreamingExperienceSettings"]
            )
        )
    if data.get("ContentRedirection") is not None:
        import capo_appstream.types.content_redirection

        out["content_redirection"] = (
            capo_appstream.types.content_redirection._deserialize_aws_json_1_1(
                data["ContentRedirection"]
            )
        )
    if data.get("WebAuthnRedirection") is not None:
        import capo_appstream.types.web_authn_redirection

        out["web_authn_redirection"] = (
            capo_appstream.types.web_authn_redirection._deserialize_aws_json_1_1(
                data["WebAuthnRedirection"]
            )
        )
    if data.get("AgentAccessConfig") is not None:
        import capo_appstream.types.agent_access_config

        out["agent_access_config"] = (
            capo_appstream.types.agent_access_config._deserialize_aws_json_1_1(
                data["AgentAccessConfig"]
            )
        )
    if data.get("StorageConnectorAuthentication") is not None:
        import capo_appstream.types.storage_connector_authentication

        out["storage_connector_authentication"] = (
            capo_appstream.types.storage_connector_authentication._deserialize_aws_json_1_1(
                data["StorageConnectorAuthentication"]
            )
        )
    if data.get("NetworkOptimizerConfiguration") is not None:
        import capo_appstream.types.network_optimizer_configuration

        out["network_optimizer_configuration"] = (
            capo_appstream.types.network_optimizer_configuration._deserialize_aws_json_1_1(
                data["NetworkOptimizerConfiguration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Stack:
    out: Stack = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_cbor(
            data["CreatedTime"]
        )
    if data.get("StorageConnectors") is not None:
        import capo_appstream.types.storage_connector_list

        out["storage_connectors"] = (
            capo_appstream.types.storage_connector_list._deserialize_cbor(
                data["StorageConnectors"]
            )
        )
    if data.get("RedirectURL") is not None:
        out["redirect_url"] = data["RedirectURL"]
    if data.get("FeedbackURL") is not None:
        out["feedback_url"] = data["FeedbackURL"]
    if data.get("StackErrors") is not None:
        import capo_appstream.types.stack_errors

        out["stack_errors"] = capo_appstream.types.stack_errors._deserialize_cbor(
            data["StackErrors"]
        )
    if data.get("UserSettings") is not None:
        import capo_appstream.types.user_setting_list

        out["user_settings"] = capo_appstream.types.user_setting_list._deserialize_cbor(
            data["UserSettings"]
        )
    if data.get("ApplicationSettings") is not None:
        import capo_appstream.types.application_settings_response

        out["application_settings"] = (
            capo_appstream.types.application_settings_response._deserialize_cbor(
                data["ApplicationSettings"]
            )
        )
    if data.get("AccessEndpoints") is not None:
        import capo_appstream.types.access_endpoint_list

        out["access_endpoints"] = (
            capo_appstream.types.access_endpoint_list._deserialize_cbor(
                data["AccessEndpoints"]
            )
        )
    if data.get("EmbedHostDomains") is not None:
        import capo_appstream.types.embed_host_domains

        out["embed_host_domains"] = (
            capo_appstream.types.embed_host_domains._deserialize_cbor(
                data["EmbedHostDomains"]
            )
        )
    if data.get("StreamingExperienceSettings") is not None:
        import capo_appstream.types.streaming_experience_settings

        out["streaming_experience_settings"] = (
            capo_appstream.types.streaming_experience_settings._deserialize_cbor(
                data["StreamingExperienceSettings"]
            )
        )
    if data.get("ContentRedirection") is not None:
        import capo_appstream.types.content_redirection

        out["content_redirection"] = (
            capo_appstream.types.content_redirection._deserialize_cbor(
                data["ContentRedirection"]
            )
        )
    if data.get("WebAuthnRedirection") is not None:
        import capo_appstream.types.web_authn_redirection

        out["web_authn_redirection"] = (
            capo_appstream.types.web_authn_redirection._deserialize_cbor(
                data["WebAuthnRedirection"]
            )
        )
    if data.get("AgentAccessConfig") is not None:
        import capo_appstream.types.agent_access_config

        out["agent_access_config"] = (
            capo_appstream.types.agent_access_config._deserialize_cbor(
                data["AgentAccessConfig"]
            )
        )
    if data.get("StorageConnectorAuthentication") is not None:
        import capo_appstream.types.storage_connector_authentication

        out["storage_connector_authentication"] = (
            capo_appstream.types.storage_connector_authentication._deserialize_cbor(
                data["StorageConnectorAuthentication"]
            )
        )
    if data.get("NetworkOptimizerConfiguration") is not None:
        import capo_appstream.types.network_optimizer_configuration

        out["network_optimizer_configuration"] = (
            capo_appstream.types.network_optimizer_configuration._deserialize_cbor(
                data["NetworkOptimizerConfiguration"]
            )
        )
    return out
