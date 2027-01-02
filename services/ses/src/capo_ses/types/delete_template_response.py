"""Generated from Smithy shape ``com.amazonaws.ses#DeleteTemplateResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class DeleteTemplateResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteTemplateResponse:
    out: DeleteTemplateResponse = {}  # type: ignore[typeddict-item]
    return out
