"""Generated from Smithy shape ``com.amazonaws.ses#CreateTemplateResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class CreateTemplateResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateTemplateResponse:
    out: CreateTemplateResponse = {}  # type: ignore[typeddict-item]
    return out
