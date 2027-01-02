"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetPolicyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.policy


class GetPolicyResponse(TypedDict, closed=True):
    policy: "capo_resiliencehubv2.types.policy.Policy"
    """<p>The requested resilience policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPolicyResponse:
    out: GetPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        import capo_resiliencehubv2.types.policy

        out["policy"] = capo_resiliencehubv2.types.policy._deserialize_json(
            data["policy"]
        )
    else:
        raise DeserializationError("GetPolicyResponse.policy required")
    return out


def _redact_sensitive(value: GetPolicyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "policy" in value:
        import capo_resiliencehubv2.types.policy

        out["policy"] = capo_resiliencehubv2.types.policy._redact_sensitive(
            value["policy"]
        )
    return out
