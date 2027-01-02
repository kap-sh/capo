"""Generated from Smithy shape ``com.amazonaws.ses#UpdateTemplateResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class UpdateTemplateResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UpdateTemplateResponse:
    out: UpdateTemplateResponse = {}  # type: ignore[typeddict-item]
    return out
