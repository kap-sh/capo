"""Generated from Smithy shape ``com.amazonaws.ses#SetActiveReceiptRuleSetResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class SetActiveReceiptRuleSetResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetActiveReceiptRuleSetResponse:
    out: SetActiveReceiptRuleSetResponse = {}  # type: ignore[typeddict-item]
    return out
