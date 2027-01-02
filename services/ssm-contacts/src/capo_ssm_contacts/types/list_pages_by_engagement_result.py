"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ListPagesByEngagementResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.pages_list
    import capo_ssm_contacts.types.pagination_token


class ListPagesByEngagementResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ssm_contacts.types.pagination_token.PaginationToken"]
    """<p>The pagination token to continue to the next page of results.</p>"""
    pages: "capo_ssm_contacts.types.pages_list.PagesList"
    """<p>The list of engagements to contact channels.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPagesByEngagementResult:
    out: ListPagesByEngagementResult = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Pages") is not None:
        import capo_ssm_contacts.types.pages_list

        out["pages"] = capo_ssm_contacts.types.pages_list._deserialize_aws_json_1_1(
            data["Pages"]
        )
    else:
        out["pages"] = []
    return out
