"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetConfigurationSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.configuration_set_name


class GetConfigurationSetRequest(TypedDict, closed=True):
    configuration_set_name: (
        "capo_pinpoint_email.types.configuration_set_name.ConfigurationSetName"
    )
    """<p>The name of the configuration set that you want to obtain more information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfigurationSetRequest) -> dict:
    out: dict = {}
    return out
