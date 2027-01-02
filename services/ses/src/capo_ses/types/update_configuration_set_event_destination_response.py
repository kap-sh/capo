"""Generated from Smithy shape ``com.amazonaws.ses#UpdateConfigurationSetEventDestinationResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class UpdateConfigurationSetEventDestinationResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UpdateConfigurationSetEventDestinationResponse:
    out: UpdateConfigurationSetEventDestinationResponse = {}  # type: ignore[typeddict-item]
    return out
