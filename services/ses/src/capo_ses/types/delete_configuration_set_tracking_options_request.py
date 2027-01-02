"""Generated from Smithy shape ``com.amazonaws.ses#DeleteConfigurationSetTrackingOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.configuration_set_name


class DeleteConfigurationSetTrackingOptionsRequest(TypedDict, closed=True):
    configuration_set_name: "capo_ses.types.configuration_set_name.ConfigurationSetName"
    """<p>The name of the configuration set.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteConfigurationSetTrackingOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}ConfigurationSetName", str(value["configuration_set_name"]))
    )
