"""Generated from Smithy shape ``com.amazonaws.configservice#GetCustomRulePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.policy_text


class GetCustomRulePolicyResponse(TypedDict, closed=True):
    policy_text: NotRequired["capo_config_service.types.policy_text.PolicyText"]
    """<p>The policy definition containing the logic for your Config Custom Policy rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCustomRulePolicyResponse:
    out: GetCustomRulePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyText") is not None:
        out["policy_text"] = data["PolicyText"]
    return out
