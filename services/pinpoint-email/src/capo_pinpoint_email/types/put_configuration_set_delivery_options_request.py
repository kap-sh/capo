"""Generated from Smithy shape ``com.amazonaws.pinpointemail#PutConfigurationSetDeliveryOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.configuration_set_name
    import capo_pinpoint_email.types.sending_pool_name
    import capo_pinpoint_email.types.tls_policy


class PutConfigurationSetDeliveryOptionsRequest(TypedDict, closed=True):
    configuration_set_name: (
        "capo_pinpoint_email.types.configuration_set_name.ConfigurationSetName"
    )
    """<p>The name of the configuration set that you want to associate with a dedicated IP pool.</p>"""
    tls_policy: NotRequired["capo_pinpoint_email.types.tls_policy.TlsPolicy"]
    """<p>Specifies whether messages that use the configuration set are required to use Transport Layer Security (TLS). If the value is <code>Require</code>, messages are only delivered if a TLS connection can be established. If the value is <code>Optional</code>, messages can be delivered in plain text if a TLS connection can't be established.</p>"""
    sending_pool_name: NotRequired[
        "capo_pinpoint_email.types.sending_pool_name.SendingPoolName"
    ]
    """<p>The name of the dedicated IP pool that you want to associate with the configuration set.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutConfigurationSetDeliveryOptionsRequest) -> dict:
    out: dict = {}
    if "tls_policy" in value:
        import capo_pinpoint_email.types.tls_policy

        out["TlsPolicy"] = capo_pinpoint_email.types.tls_policy.serialize_json(
            value["tls_policy"]
        )
    if "sending_pool_name" in value:
        out["SendingPoolName"] = value["sending_pool_name"]
    return out


def deserialize_json(data: dict) -> PutConfigurationSetDeliveryOptionsRequest:
    out: PutConfigurationSetDeliveryOptionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSetName") is not None:
        out["configuration_set_name"] = data["ConfigurationSetName"]
    else:
        out["configuration_set_name"] = ""
    if data.get("TlsPolicy") is not None:
        import capo_pinpoint_email.types.tls_policy

        out["tls_policy"] = capo_pinpoint_email.types.tls_policy.deserialize_json(
            data["TlsPolicy"]
        )
    if data.get("SendingPoolName") is not None:
        out["sending_pool_name"] = data["SendingPoolName"]
    return out
