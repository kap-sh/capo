"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeletePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn


class DeletePolicyRequest(TypedDict, closed=True):
    policy_arn: "capo_resiliencehubv2.types.arn.Arn"


# --- restJson1 ser/de ---
def _serialize_json(value: DeletePolicyRequest) -> dict:
    out: dict = {}
    out["policyArn"] = value["policy_arn"]
    return out
