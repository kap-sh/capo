"""Generated from Smithy shape ``com.amazonaws.ses#CreateConfigurationSetTrackingOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.configuration_set_name
    import capo_ses.types.tracking_options


class CreateConfigurationSetTrackingOptionsRequest(TypedDict, closed=True):
    configuration_set_name: "capo_ses.types.configuration_set_name.ConfigurationSetName"
    """<p>The name of the configuration set that the tracking options should be associated with.</p>"""
    tracking_options: "capo_ses.types.tracking_options.TrackingOptions"


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateConfigurationSetTrackingOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}ConfigurationSetName", str(value["configuration_set_name"]))
    )
    import capo_ses.types.tracking_options

    capo_ses.types.tracking_options._serialize_query(
        value["tracking_options"], pairs, f"{key_prefix}TrackingOptions"
    )
