"""Generated from Smithy shape ``com.amazonaws.kendra#ListEntityPersonasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.next_token
    import capo_kendra.types.personas_summary_list


class ListEntityPersonasResponse(TypedDict, closed=True):
    summary_items: NotRequired[
        "capo_kendra.types.personas_summary_list.PersonasSummaryList"
    ]
    """<p>An array of summary information for one or more users or groups.</p>"""
    next_token: NotRequired["capo_kendra.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve the next set of users or groups.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEntityPersonasResponse:
    out: ListEntityPersonasResponse = {}  # type: ignore[typeddict-item]
    if data.get("SummaryItems") is not None:
        import capo_kendra.types.personas_summary_list

        out["summary_items"] = (
            capo_kendra.types.personas_summary_list._deserialize_aws_json_1_1(
                data["SummaryItems"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
