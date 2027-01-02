"""Generated from Smithy shape ``com.amazonaws.fms#ListMemberAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.member_accounts
    import capo_fms.types.pagination_token


class ListMemberAccountsResponse(TypedDict, closed=True):
    member_accounts: NotRequired["capo_fms.types.member_accounts.MemberAccounts"]
    """<p>An array of account IDs.</p>"""
    next_token: NotRequired["capo_fms.types.pagination_token.PaginationToken"]
    """<p>If you have more member account IDs than the number that you specified for <code>MaxResults</code> in the request, the response includes a <code>NextToken</code> value. To list more IDs, submit another <code>ListMemberAccounts</code> request, and specify the <code>NextToken</code> value from the response in the <code>NextToken</code> value in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMemberAccountsResponse:
    out: ListMemberAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MemberAccounts") is not None:
        import capo_fms.types.member_accounts

        out["member_accounts"] = (
            capo_fms.types.member_accounts._deserialize_aws_json_1_1(
                data["MemberAccounts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListMemberAccountsResponse:
    out: ListMemberAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MemberAccounts") is not None:
        import capo_fms.types.member_accounts

        out["member_accounts"] = capo_fms.types.member_accounts._deserialize_cbor(
            data["MemberAccounts"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
