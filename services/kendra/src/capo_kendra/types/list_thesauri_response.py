"""Generated from Smithy shape ``com.amazonaws.kendra#ListThesauriResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.next_token
    import capo_kendra.types.thesaurus_summary_items


class ListThesauriResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_kendra.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of thesauri. </p>"""
    thesaurus_summary_items: NotRequired[
        "capo_kendra.types.thesaurus_summary_items.ThesaurusSummaryItems"
    ]
    """<p>An array of summary information for a thesaurus or multiple thesauri.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListThesauriResponse:
    out: ListThesauriResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ThesaurusSummaryItems") is not None:
        import capo_kendra.types.thesaurus_summary_items

        out["thesaurus_summary_items"] = (
            capo_kendra.types.thesaurus_summary_items._deserialize_aws_json_1_1(
                data["ThesaurusSummaryItems"]
            )
        )
    return out
