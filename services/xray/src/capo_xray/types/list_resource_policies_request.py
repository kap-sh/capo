"""Generated from Smithy shape ``com.amazonaws.xray#ListResourcePoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.resource_policy_next_token


class ListResourcePoliciesRequest(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_xray.types.resource_policy_next_token.ResourcePolicyNextToken"
    ]
    """<p>Not currently supported.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListResourcePoliciesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
