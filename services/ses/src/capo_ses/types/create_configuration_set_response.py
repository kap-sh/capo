"""Generated from Smithy shape ``com.amazonaws.ses#CreateConfigurationSetResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class CreateConfigurationSetResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateConfigurationSetResponse:
    out: CreateConfigurationSetResponse = {}  # type: ignore[typeddict-item]
    return out
