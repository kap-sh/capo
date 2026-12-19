"""Generated from Smithy shape ``com.amazonaws.coda#ListLinkedAccountsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.linked_account_summary_list
    import capo_coda.types.next_token


class ListLinkedAccountsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token to pass to the next request. This member is present only when more results are available.</p>"""
    linked_accounts: (
        "capo_coda.types.linked_account_summary_list.LinkedAccountSummaryList"
    )
    """<p>A list of linked accounts.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListLinkedAccountsOutput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_coda.types.linked_account_summary_list

    out["LinkedAccounts"] = (
        capo_coda.types.linked_account_summary_list.serialize_aws_json_1_0(
            value["linked_accounts"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListLinkedAccountsOutput:
    out: ListLinkedAccountsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("LinkedAccounts") is not None:
        import capo_coda.types.linked_account_summary_list

        out["linked_accounts"] = (
            capo_coda.types.linked_account_summary_list.deserialize_aws_json_1_0(
                data["LinkedAccounts"]
            )
        )
    else:
        out["linked_accounts"] = []
    return out
