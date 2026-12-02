"""Generated from Smithy shape ``com.amazonaws.continuum#ListSupplyChainPolicyExceptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.next_token
    import capo_continuum.types.policy_exception_summary_list


class ListSupplyChainPolicyExceptionsResponse(TypedDict, closed=True):
    exceptions: (
        "capo_continuum.types.policy_exception_summary_list.PolicyExceptionSummaryList"
    )
    """<p>The policy exceptions.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token to pass in the next call to get the next page of policy exceptions. Absent when there are no more policy exceptions.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSupplyChainPolicyExceptionsResponse) -> dict:
    out: dict = {}
    import capo_continuum.types.policy_exception_summary_list

    out["exceptions"] = (
        capo_continuum.types.policy_exception_summary_list.serialize_json(
            value["exceptions"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListSupplyChainPolicyExceptionsResponse:
    out: ListSupplyChainPolicyExceptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("exceptions") is not None:
        import capo_continuum.types.policy_exception_summary_list

        out["exceptions"] = (
            capo_continuum.types.policy_exception_summary_list.deserialize_json(
                data["exceptions"]
            )
        )
    else:
        out["exceptions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
