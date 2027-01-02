"""Generated from Smithy shape ``com.amazonaws.ses#CreateReceiptFilterResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class CreateReceiptFilterResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateReceiptFilterResponse:
    out: CreateReceiptFilterResponse = {}  # type: ignore[typeddict-item]
    return out
