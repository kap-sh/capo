"""Generated from Smithy shape ``com.amazonaws.quicksight#ListPrincipalsForPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.list_principals_for_policy_response_next_token_string
    import capo_quicksight.types.policy_principal_list


class ListPrincipalsForPolicyResponse(TypedDict, closed=True):
    principals: "capo_quicksight.types.policy_principal_list.PolicyPrincipalList"
    """<p>A list of principals that the policy is assigned to.</p>"""
    next_token: NotRequired[
        "capo_quicksight.types.list_principals_for_policy_response_next_token_string.ListPrincipalsForPolicyResponseNextTokenString"
    ]
    """<p>The token for the next page of results. This value is absent if there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPrincipalsForPolicyResponse) -> dict:
    out: dict = {}
    import capo_quicksight.types.policy_principal_list

    out["Principals"] = capo_quicksight.types.policy_principal_list.serialize_json(
        value["principals"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListPrincipalsForPolicyResponse:
    out: ListPrincipalsForPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Principals") is not None:
        import capo_quicksight.types.policy_principal_list

        out["principals"] = (
            capo_quicksight.types.policy_principal_list.deserialize_json(
                data["Principals"]
            )
        )
    else:
        out["principals"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
