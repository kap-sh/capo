"""Generated from Smithy shape ``com.amazonaws.appflow#RegisterConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.client_token
    import capo_appflow.types.connector_label
    import capo_appflow.types.connector_provisioning_config
    import capo_appflow.types.connector_provisioning_type
    import capo_appflow.types.description


class RegisterConnectorRequest(TypedDict, closed=True):
    connector_label: NotRequired["capo_appflow.types.connector_label.ConnectorLabel"]
    """<p> The name of the connector. The name is unique for each <code>ConnectorRegistration</code> in your Amazon Web Services account.</p>"""
    description: NotRequired["capo_appflow.types.description.Description"]
    """<p>A description about the connector that's being registered.</p>"""
    connector_provisioning_type: NotRequired[
        "capo_appflow.types.connector_provisioning_type.ConnectorProvisioningType"
    ]
    """<p>The provisioning type of the connector. Currently the only supported value is LAMBDA. </p>"""
    connector_provisioning_config: NotRequired[
        "capo_appflow.types.connector_provisioning_config.ConnectorProvisioningConfig"
    ]
    """<p>The provisioning type of the connector. Currently the only supported value is LAMBDA.</p>"""
    client_token: NotRequired["capo_appflow.types.client_token.ClientToken"]
    """<p>The <code>clientToken</code> parameter is an idempotency token. It ensures that your <code>RegisterConnector</code> request completes only once. You choose the value to pass. For example, if you don't receive a response from your request, you can safely retry the request with the same <code>clientToken</code> parameter value.</p> <p>If you omit a <code>clientToken</code> value, the Amazon Web Services SDK that you are using inserts a value for you. This way, the SDK can safely retry requests multiple times after a network error. You must provide your own value for other use cases.</p> <p>If you specify input parameters that differ from your first request, an error occurs. If you use a different value for <code>clientToken</code>, Amazon AppFlow considers it a new call to <code>RegisterConnector</code>. The token is active for 8 hours.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterConnectorRequest) -> dict:
    out: dict = {}
    if "connector_label" in value:
        out["connectorLabel"] = value["connector_label"]
    if "description" in value:
        out["description"] = value["description"]
    if "connector_provisioning_type" in value:
        import capo_appflow.types.connector_provisioning_type

        out["connectorProvisioningType"] = (
            capo_appflow.types.connector_provisioning_type._serialize_json(
                value["connector_provisioning_type"]
            )
        )
    if "connector_provisioning_config" in value:
        import capo_appflow.types.connector_provisioning_config

        out["connectorProvisioningConfig"] = (
            capo_appflow.types.connector_provisioning_config._serialize_json(
                value["connector_provisioning_config"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
