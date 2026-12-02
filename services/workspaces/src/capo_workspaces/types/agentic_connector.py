"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_activation_status
    import capo_workspaces.types.agentic_connector_arguments
    import capo_workspaces.types.agentic_connector_auth_type
    import capo_workspaces.types.agentic_connector_command
    import capo_workspaces.types.agentic_connector_description
    import capo_workspaces.types.agentic_connector_id
    import capo_workspaces.types.agentic_connector_name
    import capo_workspaces.types.agentic_connector_o_auth_config
    import capo_workspaces.types.agentic_connector_server_type
    import capo_workspaces.types.agentic_connector_tool_names
    import capo_workspaces.types.agentic_connector_url
    import capo_workspaces.types.secrets_manager_arn
    import capo_workspaces.types.timestamp


class AgenticConnector(TypedDict, closed=True):
    id: "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
    """<p>The identifier of the connector.</p>"""
    name: "capo_workspaces.types.agentic_connector_name.AgenticConnectorName"
    """<p>The name of the connector.</p>"""
    description: NotRequired[
        "capo_workspaces.types.agentic_connector_description.AgenticConnectorDescription"
    ]
    """<p>The description of the connector.</p>"""
    server_type: (
        "capo_workspaces.types.agentic_connector_server_type.AgenticConnectorServerType"
    )
    """<p>Where the connector's server runs:</p> <ul> <li> <p> <code>HOSTED</code> – The server is accessed through a URL.</p> </li> <li> <p> <code>LOCAL</code> – The server runs on the WorkSpace.</p> </li> </ul>"""
    url: NotRequired["capo_workspaces.types.agentic_connector_url.AgenticConnectorUrl"]
    """<p>The URL of a hosted connector's server.</p>"""
    command: NotRequired[
        "capo_workspaces.types.agentic_connector_command.AgenticConnectorCommand"
    ]
    """<p>The command that starts a local connector's server.</p>"""
    args: NotRequired[
        "capo_workspaces.types.agentic_connector_arguments.AgenticConnectorArguments"
    ]
    """<p>The arguments passed to a local connector's command.</p>"""
    auth_type: (
        "capo_workspaces.types.agentic_connector_auth_type.AgenticConnectorAuthType"
    )
    """<p>How the connector authenticates:</p> <ul> <li> <p> <code>OAUTH</code> – The connector uses OAuth.</p> </li> <li> <p> <code>API_KEY</code> – The connector uses an API key.</p> </li> <li> <p> <code>NONE</code> – The connector doesn't require authentication.</p> </li> </ul>"""
    o_auth_config: NotRequired[
        "capo_workspaces.types.agentic_connector_o_auth_config.AgenticConnectorOAuthConfig"
    ]
    """<p>The OAuth settings, when <code>AuthType</code> is <code>OAUTH</code>.</p>"""
    api_key_secret_arn: NotRequired[
        "capo_workspaces.types.secrets_manager_arn.SecretsManagerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that holds the API key, when <code>AuthType</code> is <code>API_KEY</code>. This field is absent when <code>AuthType</code> isn't <code>API_KEY</code>.</p>"""
    allowed_tools: NotRequired[
        "capo_workspaces.types.agentic_connector_tool_names.AgenticConnectorToolNames"
    ]
    """<p>The connector tools the agent can use. If absent, all tools not in <code>BlockedTools</code> are allowed.</p>"""
    blocked_tools: NotRequired[
        "capo_workspaces.types.agentic_connector_tool_names.AgenticConnectorToolNames"
    ]
    """<p>The connector tools the agent can't use.</p>"""
    created_at: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The creation time of the connector. You might not see this field for every connector.</p>"""
    updated_at: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The time when the connector's activation status last changed for your account. Your account doesn't see this field for a connector it has never activated.</p>"""
    activation_status: "capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus"
    """<p>The activation status of the connector for your account:</p> <ul> <li> <p> <code>ACTIVATED</code> – You activated the connector.</p> </li> <li> <p> <code>DEACTIVATED</code> – You deactivated the connector.</p> </li> <li> <p> <code>PENDING</code> – The service is activating the connector.</p> </li> <li> <p> <code>PENDING_DELETE</code> – The service is deactivating the connector.</p> </li> <li> <p> <code>ACTIVATION_ERROR</code> – The service couldn't activate the connector.</p> </li> <li> <p> <code>DEACTIVATION_ERROR</code> – The service couldn't deactivate the connector.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnector) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_workspaces.types.agentic_connector_server_type

    out["ServerType"] = (
        capo_workspaces.types.agentic_connector_server_type.serialize_aws_json_1_1(
            value["server_type"]
        )
    )
    if "url" in value:
        out["Url"] = value["url"]
    if "command" in value:
        out["Command"] = value["command"]
    if "args" in value:
        import capo_workspaces.types.agentic_connector_arguments

        out["Args"] = (
            capo_workspaces.types.agentic_connector_arguments.serialize_aws_json_1_1(
                value["args"]
            )
        )
    import capo_workspaces.types.agentic_connector_auth_type

    out["AuthType"] = (
        capo_workspaces.types.agentic_connector_auth_type.serialize_aws_json_1_1(
            value["auth_type"]
        )
    )
    if "o_auth_config" in value:
        import capo_workspaces.types.agentic_connector_o_auth_config

        out["OAuthConfig"] = (
            capo_workspaces.types.agentic_connector_o_auth_config.serialize_aws_json_1_1(
                value["o_auth_config"]
            )
        )
    if "api_key_secret_arn" in value:
        out["ApiKeySecretArn"] = value["api_key_secret_arn"]
    if "allowed_tools" in value:
        import capo_workspaces.types.agentic_connector_tool_names

        out["AllowedTools"] = (
            capo_workspaces.types.agentic_connector_tool_names.serialize_aws_json_1_1(
                value["allowed_tools"]
            )
        )
    if "blocked_tools" in value:
        import capo_workspaces.types.agentic_connector_tool_names

        out["BlockedTools"] = (
            capo_workspaces.types.agentic_connector_tool_names.serialize_aws_json_1_1(
                value["blocked_tools"]
            )
        )
    if "created_at" in value:
        import capo_workspaces.types.timestamp

        out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_workspaces.types.timestamp

        out["UpdatedAt"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
            value["updated_at"]
        )
    import capo_workspaces.types.agentic_connector_activation_status

    out["ActivationStatus"] = (
        capo_workspaces.types.agentic_connector_activation_status.serialize_aws_json_1_1(
            value["activation_status"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticConnector:
    out: AgenticConnector = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ServerType") is not None:
        import capo_workspaces.types.agentic_connector_server_type

        out["server_type"] = (
            capo_workspaces.types.agentic_connector_server_type.deserialize_aws_json_1_1(
                data["ServerType"]
            )
        )
    else:
        import typing

        out["server_type"] = typing.cast(
            "capo_workspaces.types.agentic_connector_server_type.AgenticConnectorServerType",
            "",
        )
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("Command") is not None:
        out["command"] = data["Command"]
    if data.get("Args") is not None:
        import capo_workspaces.types.agentic_connector_arguments

        out["args"] = (
            capo_workspaces.types.agentic_connector_arguments.deserialize_aws_json_1_1(
                data["Args"]
            )
        )
    if data.get("AuthType") is not None:
        import capo_workspaces.types.agentic_connector_auth_type

        out["auth_type"] = (
            capo_workspaces.types.agentic_connector_auth_type.deserialize_aws_json_1_1(
                data["AuthType"]
            )
        )
    else:
        import typing

        out["auth_type"] = typing.cast(
            "capo_workspaces.types.agentic_connector_auth_type.AgenticConnectorAuthType",
            "",
        )
    if data.get("OAuthConfig") is not None:
        import capo_workspaces.types.agentic_connector_o_auth_config

        out["o_auth_config"] = (
            capo_workspaces.types.agentic_connector_o_auth_config.deserialize_aws_json_1_1(
                data["OAuthConfig"]
            )
        )
    if data.get("ApiKeySecretArn") is not None:
        out["api_key_secret_arn"] = data["ApiKeySecretArn"]
    if data.get("AllowedTools") is not None:
        import capo_workspaces.types.agentic_connector_tool_names

        out["allowed_tools"] = (
            capo_workspaces.types.agentic_connector_tool_names.deserialize_aws_json_1_1(
                data["AllowedTools"]
            )
        )
    if data.get("BlockedTools") is not None:
        import capo_workspaces.types.agentic_connector_tool_names

        out["blocked_tools"] = (
            capo_workspaces.types.agentic_connector_tool_names.deserialize_aws_json_1_1(
                data["BlockedTools"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["updated_at"] = capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("ActivationStatus") is not None:
        import capo_workspaces.types.agentic_connector_activation_status

        out["activation_status"] = (
            capo_workspaces.types.agentic_connector_activation_status.deserialize_aws_json_1_1(
                data["ActivationStatus"]
            )
        )
    else:
        import typing

        out["activation_status"] = typing.cast(
            "capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus",
            "",
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnector) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_workspaces.types.agentic_connector_server_type

    out["ServerType"] = (
        capo_workspaces.types.agentic_connector_server_type.serialize_cbor(
            value["server_type"]
        )
    )
    if "url" in value:
        out["Url"] = value["url"]
    if "command" in value:
        out["Command"] = value["command"]
    if "args" in value:
        import capo_workspaces.types.agentic_connector_arguments

        out["Args"] = capo_workspaces.types.agentic_connector_arguments.serialize_cbor(
            value["args"]
        )
    import capo_workspaces.types.agentic_connector_auth_type

    out["AuthType"] = capo_workspaces.types.agentic_connector_auth_type.serialize_cbor(
        value["auth_type"]
    )
    if "o_auth_config" in value:
        import capo_workspaces.types.agentic_connector_o_auth_config

        out["OAuthConfig"] = (
            capo_workspaces.types.agentic_connector_o_auth_config.serialize_cbor(
                value["o_auth_config"]
            )
        )
    if "api_key_secret_arn" in value:
        out["ApiKeySecretArn"] = value["api_key_secret_arn"]
    if "allowed_tools" in value:
        import capo_workspaces.types.agentic_connector_tool_names

        out["AllowedTools"] = (
            capo_workspaces.types.agentic_connector_tool_names.serialize_cbor(
                value["allowed_tools"]
            )
        )
    if "blocked_tools" in value:
        import capo_workspaces.types.agentic_connector_tool_names

        out["BlockedTools"] = (
            capo_workspaces.types.agentic_connector_tool_names.serialize_cbor(
                value["blocked_tools"]
            )
        )
    if "created_at" in value:
        import capo_workspaces.types.timestamp

        out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_workspaces.types.timestamp

        out["UpdatedAt"] = capo_workspaces.types.timestamp.serialize_cbor(
            value["updated_at"]
        )
    import capo_workspaces.types.agentic_connector_activation_status

    out["ActivationStatus"] = (
        capo_workspaces.types.agentic_connector_activation_status.serialize_cbor(
            value["activation_status"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> AgenticConnector:
    out: AgenticConnector = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ServerType") is not None:
        import capo_workspaces.types.agentic_connector_server_type

        out["server_type"] = (
            capo_workspaces.types.agentic_connector_server_type.deserialize_cbor(
                data["ServerType"]
            )
        )
    else:
        import typing

        out["server_type"] = typing.cast(
            "capo_workspaces.types.agentic_connector_server_type.AgenticConnectorServerType",
            "",
        )
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("Command") is not None:
        out["command"] = data["Command"]
    if data.get("Args") is not None:
        import capo_workspaces.types.agentic_connector_arguments

        out["args"] = (
            capo_workspaces.types.agentic_connector_arguments.deserialize_cbor(
                data["Args"]
            )
        )
    if data.get("AuthType") is not None:
        import capo_workspaces.types.agentic_connector_auth_type

        out["auth_type"] = (
            capo_workspaces.types.agentic_connector_auth_type.deserialize_cbor(
                data["AuthType"]
            )
        )
    else:
        import typing

        out["auth_type"] = typing.cast(
            "capo_workspaces.types.agentic_connector_auth_type.AgenticConnectorAuthType",
            "",
        )
    if data.get("OAuthConfig") is not None:
        import capo_workspaces.types.agentic_connector_o_auth_config

        out["o_auth_config"] = (
            capo_workspaces.types.agentic_connector_o_auth_config.deserialize_cbor(
                data["OAuthConfig"]
            )
        )
    if data.get("ApiKeySecretArn") is not None:
        out["api_key_secret_arn"] = data["ApiKeySecretArn"]
    if data.get("AllowedTools") is not None:
        import capo_workspaces.types.agentic_connector_tool_names

        out["allowed_tools"] = (
            capo_workspaces.types.agentic_connector_tool_names.deserialize_cbor(
                data["AllowedTools"]
            )
        )
    if data.get("BlockedTools") is not None:
        import capo_workspaces.types.agentic_connector_tool_names

        out["blocked_tools"] = (
            capo_workspaces.types.agentic_connector_tool_names.deserialize_cbor(
                data["BlockedTools"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["updated_at"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["UpdatedAt"]
        )
    if data.get("ActivationStatus") is not None:
        import capo_workspaces.types.agentic_connector_activation_status

        out["activation_status"] = (
            capo_workspaces.types.agentic_connector_activation_status.deserialize_cbor(
                data["ActivationStatus"]
            )
        )
    else:
        import typing

        out["activation_status"] = typing.cast(
            "capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus",
            "",
        )
    return out
