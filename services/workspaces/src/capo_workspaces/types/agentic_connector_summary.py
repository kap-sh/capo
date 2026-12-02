"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_activation_status
    import capo_workspaces.types.agentic_connector_auth_type
    import capo_workspaces.types.agentic_connector_description
    import capo_workspaces.types.agentic_connector_id
    import capo_workspaces.types.agentic_connector_name
    import capo_workspaces.types.agentic_connector_server_type


class AgenticConnectorSummary(TypedDict, closed=True):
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
    auth_type: (
        "capo_workspaces.types.agentic_connector_auth_type.AgenticConnectorAuthType"
    )
    """<p>How the connector authenticates:</p> <ul> <li> <p> <code>OAUTH</code> – The connector uses OAuth.</p> </li> <li> <p> <code>API_KEY</code> – The connector uses an API key.</p> </li> <li> <p> <code>NONE</code> – The connector doesn't require authentication.</p> </li> </ul>"""
    activation_status: "capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus"
    """<p>The activation status of the connector for your account:</p> <ul> <li> <p> <code>ACTIVATED</code> – You activated the connector.</p> </li> <li> <p> <code>DEACTIVATED</code> – You deactivated the connector.</p> </li> <li> <p> <code>PENDING</code> – The service is activating the connector.</p> </li> <li> <p> <code>PENDING_DELETE</code> – The service is deactivating the connector.</p> </li> <li> <p> <code>ACTIVATION_ERROR</code> – The service couldn't activate the connector.</p> </li> <li> <p> <code>DEACTIVATION_ERROR</code> – The service couldn't deactivate the connector.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorSummary) -> dict:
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
    import capo_workspaces.types.agentic_connector_auth_type

    out["AuthType"] = (
        capo_workspaces.types.agentic_connector_auth_type.serialize_aws_json_1_1(
            value["auth_type"]
        )
    )
    import capo_workspaces.types.agentic_connector_activation_status

    out["ActivationStatus"] = (
        capo_workspaces.types.agentic_connector_activation_status.serialize_aws_json_1_1(
            value["activation_status"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticConnectorSummary:
    out: AgenticConnectorSummary = {}  # type: ignore[typeddict-item]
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
def serialize_cbor(value: AgenticConnectorSummary) -> dict:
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
    import capo_workspaces.types.agentic_connector_auth_type

    out["AuthType"] = capo_workspaces.types.agentic_connector_auth_type.serialize_cbor(
        value["auth_type"]
    )
    import capo_workspaces.types.agentic_connector_activation_status

    out["ActivationStatus"] = (
        capo_workspaces.types.agentic_connector_activation_status.serialize_cbor(
            value["activation_status"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> AgenticConnectorSummary:
    out: AgenticConnectorSummary = {}  # type: ignore[typeddict-item]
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
