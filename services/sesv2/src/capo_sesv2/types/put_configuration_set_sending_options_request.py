"""Generated from Smithy shape ``com.amazonaws.sesv2#PutConfigurationSetSendingOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.configuration_set_name
    import capo_sesv2.types.enabled


class PutConfigurationSetSendingOptionsRequest(TypedDict, closed=True):
    configuration_set_name: (
        "capo_sesv2.types.configuration_set_name.ConfigurationSetName"
    )
    """<p>The name of the configuration set to enable or disable email sending for.</p>"""
    sending_enabled: NotRequired["capo_sesv2.types.enabled.Enabled"]
    """<p>If <code>true</code>, email sending is enabled for the configuration set. If <code>false</code>, email sending is disabled for the configuration set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutConfigurationSetSendingOptionsRequest) -> dict:
    out: dict = {}
    if "sending_enabled" in value:
        out["SendingEnabled"] = value["sending_enabled"]
    return out
