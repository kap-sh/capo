"""Generated from Smithy shape ``com.amazonaws.iot#GetEffectivePoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.effective_policies


class GetEffectivePoliciesResponse(TypedDict, closed=True):
    effective_policies: NotRequired[
        "capo_iot.types.effective_policies.EffectivePolicies"
    ]
    """<p>The effective policies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEffectivePoliciesResponse:
    out: GetEffectivePoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("effectivePolicies") is not None:
        import capo_iot.types.effective_policies

        out["effective_policies"] = capo_iot.types.effective_policies._deserialize_json(
            data["effectivePolicies"]
        )
    return out
