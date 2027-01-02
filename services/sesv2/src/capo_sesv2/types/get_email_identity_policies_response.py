"""Generated from Smithy shape ``com.amazonaws.sesv2#GetEmailIdentityPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.policy_map


class GetEmailIdentityPoliciesResponse(TypedDict, closed=True):
    policies: NotRequired["capo_sesv2.types.policy_map.PolicyMap"]
    """<p>A map of policy names to policies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEmailIdentityPoliciesResponse:
    out: GetEmailIdentityPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policies") is not None:
        import capo_sesv2.types.policy_map

        out["policies"] = capo_sesv2.types.policy_map._deserialize_json(
            data["Policies"]
        )
    return out
