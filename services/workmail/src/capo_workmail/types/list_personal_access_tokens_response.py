"""Generated from Smithy shape ``com.amazonaws.workmail#ListPersonalAccessTokensResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.next_token
    import capo_workmail.types.personal_access_token_summary_list


class ListPersonalAccessTokensResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p> The token from the previous response to query the next page.</p>"""
    personal_access_token_summaries: NotRequired[
        "capo_workmail.types.personal_access_token_summary_list.PersonalAccessTokenSummaryList"
    ]
    """<p> Lists all the personal tokens in an organization or user, if user ID is provided. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPersonalAccessTokensResponse:
    out: ListPersonalAccessTokensResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PersonalAccessTokenSummaries") is not None:
        import capo_workmail.types.personal_access_token_summary_list

        out["personal_access_token_summaries"] = (
            capo_workmail.types.personal_access_token_summary_list._deserialize_aws_json_1_1(
                data["PersonalAccessTokenSummaries"]
            )
        )
    return out
