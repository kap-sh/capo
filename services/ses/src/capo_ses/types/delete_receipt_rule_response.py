"""Generated from Smithy shape ``com.amazonaws.ses#DeleteReceiptRuleResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class DeleteReceiptRuleResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteReceiptRuleResponse:
    out: DeleteReceiptRuleResponse = {}  # type: ignore[typeddict-item]
    return out
