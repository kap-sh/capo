"""Generated from Smithy shape ``com.amazonaws.ses#CreateConfigurationSetTrackingOptionsResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class CreateConfigurationSetTrackingOptionsResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateConfigurationSetTrackingOptionsResponse:
    out: CreateConfigurationSetTrackingOptionsResponse = {}  # type: ignore[typeddict-item]
    return out
