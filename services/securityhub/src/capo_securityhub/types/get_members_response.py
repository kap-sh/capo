"""Generated from Smithy shape ``com.amazonaws.securityhub#GetMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.member_list
    import capo_securityhub.types.result_list


class GetMembersResponse(TypedDict, closed=True):
    members: NotRequired["capo_securityhub.types.member_list.MemberList"]
    """<p>The list of details about the Security Hub CSPM member accounts.</p>"""
    unprocessed_accounts: NotRequired["capo_securityhub.types.result_list.ResultList"]
    """<p>The list of Amazon Web Services accounts that could not be processed. For each account, the list includes the account ID and the email address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMembersResponse:
    out: GetMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Members") is not None:
        import capo_securityhub.types.member_list

        out["members"] = capo_securityhub.types.member_list._deserialize_json(
            data["Members"]
        )
    if data.get("UnprocessedAccounts") is not None:
        import capo_securityhub.types.result_list

        out["unprocessed_accounts"] = (
            capo_securityhub.types.result_list._deserialize_json(
                data["UnprocessedAccounts"]
            )
        )
    return out
