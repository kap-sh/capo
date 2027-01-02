"""Generated from Smithy shape ``com.amazonaws.ses#DeleteConfigurationSetEventDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.configuration_set_name
    import capo_ses.types.event_destination_name


class DeleteConfigurationSetEventDestinationRequest(TypedDict, closed=True):
    configuration_set_name: "capo_ses.types.configuration_set_name.ConfigurationSetName"
    """<p>The name of the configuration set from which to delete the event destination.</p>"""
    event_destination_name: "capo_ses.types.event_destination_name.EventDestinationName"
    """<p>The name of the event destination to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteConfigurationSetEventDestinationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}ConfigurationSetName", str(value["configuration_set_name"]))
    )
    pairs.append(
        (f"{key_prefix}EventDestinationName", str(value["event_destination_name"]))
    )
