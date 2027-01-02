"""Generated from Smithy shape ``com.amazonaws.bedrock#SupportTerm``."""

from typing_extensions import NotRequired, TypedDict


class SupportTerm(TypedDict, closed=True):
    refund_policy_description: NotRequired["str"]
    """<p>Describes the refund policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SupportTerm:
    out: SupportTerm = {}  # type: ignore[typeddict-item]
    if data.get("refundPolicyDescription") is not None:
        out["refund_policy_description"] = data["refundPolicyDescription"]
    return out
