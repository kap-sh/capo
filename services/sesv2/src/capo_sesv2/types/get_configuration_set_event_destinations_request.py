"""Generated from Smithy shape ``com.amazonaws.sesv2#GetConfigurationSetEventDestinationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.configuration_set_name


class GetConfigurationSetEventDestinationsRequest(TypedDict, closed=True):
    configuration_set_name: (
        "capo_sesv2.types.configuration_set_name.ConfigurationSetName"
    )
    """<p>The name of the configuration set that contains the event destination.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfigurationSetEventDestinationsRequest) -> dict:
    out: dict = {}
    return out
