"""Generated from Smithy shape ``com.amazonaws.kendra#ListFaqsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.faq_summary_items
    import capo_kendra.types.next_token


class ListFaqsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_kendra.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of FAQs.</p>"""
    faq_summary_items: NotRequired[
        "capo_kendra.types.faq_summary_items.FaqSummaryItems"
    ]
    """<p>Summary information about the FAQs for a specified index.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFaqsResponse:
    out: ListFaqsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("FaqSummaryItems") is not None:
        import capo_kendra.types.faq_summary_items

        out["faq_summary_items"] = (
            capo_kendra.types.faq_summary_items._deserialize_aws_json_1_1(
                data["FaqSummaryItems"]
            )
        )
    return out
