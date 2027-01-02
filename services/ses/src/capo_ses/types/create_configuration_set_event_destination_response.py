"""Generated from Smithy shape ``com.amazonaws.ses#CreateConfigurationSetEventDestinationResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class CreateConfigurationSetEventDestinationResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateConfigurationSetEventDestinationResponse:
    out: CreateConfigurationSetEventDestinationResponse = {}  # type: ignore[typeddict-item]
    return out
