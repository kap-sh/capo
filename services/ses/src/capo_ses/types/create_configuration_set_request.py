"""Generated from Smithy shape ``com.amazonaws.ses#CreateConfigurationSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.configuration_set


class CreateConfigurationSetRequest(TypedDict, closed=True):
    configuration_set: "capo_ses.types.configuration_set.ConfigurationSet"
    """<p>A data structure that contains the name of the configuration set.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateConfigurationSetRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_ses.types.configuration_set

    capo_ses.types.configuration_set._serialize_query(
        value["configuration_set"], pairs, f"{key_prefix}ConfigurationSet"
    )
