"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.arn
    import capo_appflow.types.connection_mode
    import capo_appflow.types.connector_label
    import capo_appflow.types.connector_profile_arn
    import capo_appflow.types.connector_profile_name
    import capo_appflow.types.connector_profile_properties
    import capo_appflow.types.connector_type
    import capo_appflow.types.date
    import capo_appflow.types.private_connection_provisioning_state


class ConnectorProfile(TypedDict, closed=True):
    connector_profile_arn: NotRequired[
        "capo_appflow.types.connector_profile_arn.ConnectorProfileArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the connector profile. </p>"""
    connector_profile_name: NotRequired[
        "capo_appflow.types.connector_profile_name.ConnectorProfileName"
    ]
    """<p> The name of the connector profile. The name is unique for each <code>ConnectorProfile</code> in the Amazon Web Services account. </p>"""
    connector_type: NotRequired["capo_appflow.types.connector_type.ConnectorType"]
    """<p> The type of connector, such as Salesforce, Amplitude, and so on. </p>"""
    connector_label: NotRequired["capo_appflow.types.connector_label.ConnectorLabel"]
    """<p>The label for the connector profile being created.</p>"""
    connection_mode: NotRequired["capo_appflow.types.connection_mode.ConnectionMode"]
    """<p> Indicates the connection mode and if it is public or private. </p>"""
    credentials_arn: NotRequired["capo_appflow.types.arn.ARN"]
    """<p> The Amazon Resource Name (ARN) of the connector profile credentials. </p>"""
    connector_profile_properties: NotRequired[
        "capo_appflow.types.connector_profile_properties.ConnectorProfileProperties"
    ]
    """<p> The connector-specific properties of the profile configuration. </p>"""
    created_at: NotRequired["capo_appflow.types.date.Date"]
    """<p> Specifies when the connector profile was created. </p>"""
    last_updated_at: NotRequired["capo_appflow.types.date.Date"]
    """<p> Specifies when the connector profile was last updated. </p>"""
    private_connection_provisioning_state: NotRequired[
        "capo_appflow.types.private_connection_provisioning_state.PrivateConnectionProvisioningState"
    ]
    """<p> Specifies the private connection provisioning state. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorProfile:
    out: ConnectorProfile = {}  # type: ignore[typeddict-item]
    if data.get("connectorProfileArn") is not None:
        out["connector_profile_arn"] = data["connectorProfileArn"]
    if data.get("connectorProfileName") is not None:
        out["connector_profile_name"] = data["connectorProfileName"]
    if data.get("connectorType") is not None:
        import capo_appflow.types.connector_type

        out["connector_type"] = capo_appflow.types.connector_type._deserialize_json(
            data["connectorType"]
        )
    if data.get("connectorLabel") is not None:
        out["connector_label"] = data["connectorLabel"]
    if data.get("connectionMode") is not None:
        import capo_appflow.types.connection_mode

        out["connection_mode"] = capo_appflow.types.connection_mode._deserialize_json(
            data["connectionMode"]
        )
    if data.get("credentialsArn") is not None:
        out["credentials_arn"] = data["credentialsArn"]
    if data.get("connectorProfileProperties") is not None:
        import capo_appflow.types.connector_profile_properties

        out["connector_profile_properties"] = (
            capo_appflow.types.connector_profile_properties._deserialize_json(
                data["connectorProfileProperties"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_appflow.types.date

        out["created_at"] = capo_appflow.types.date._deserialize_json(data["createdAt"])
    if data.get("lastUpdatedAt") is not None:
        import capo_appflow.types.date

        out["last_updated_at"] = capo_appflow.types.date._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("privateConnectionProvisioningState") is not None:
        import capo_appflow.types.private_connection_provisioning_state

        out["private_connection_provisioning_state"] = (
            capo_appflow.types.private_connection_provisioning_state._deserialize_json(
                data["privateConnectionProvisioningState"]
            )
        )
    return out
