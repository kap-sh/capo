"""Generated from Smithy shape ``com.amazonaws.ses#SetReceiptRulePositionResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class SetReceiptRulePositionResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetReceiptRulePositionResponse:
    out: SetReceiptRulePositionResponse = {}  # type: ignore[typeddict-item]
    return out
