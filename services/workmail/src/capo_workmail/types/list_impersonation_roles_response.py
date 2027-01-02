"""Generated from Smithy shape ``com.amazonaws.workmail#ListImpersonationRolesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.impersonation_role_list
    import capo_workmail.types.next_token


class ListImpersonationRolesResponse(TypedDict, closed=True):
    roles: NotRequired[
        "capo_workmail.types.impersonation_role_list.ImpersonationRoleList"
    ]
    """<p>The list of impersonation roles under the given WorkMail organization.</p>"""
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. The value is <code>null</code> when there are no results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListImpersonationRolesResponse:
    out: ListImpersonationRolesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Roles") is not None:
        import capo_workmail.types.impersonation_role_list

        out["roles"] = (
            capo_workmail.types.impersonation_role_list._deserialize_aws_json_1_1(
                data["Roles"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
