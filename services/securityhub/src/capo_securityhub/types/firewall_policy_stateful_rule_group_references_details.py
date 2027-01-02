"""Generated from Smithy shape ``com.amazonaws.securityhub#FirewallPolicyStatefulRuleGroupReferencesDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class FirewallPolicyStatefulRuleGroupReferencesDetails(TypedDict, closed=True):
    resource_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the stateful rule group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FirewallPolicyStatefulRuleGroupReferencesDetails) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    return out


def _deserialize_json(data: dict) -> FirewallPolicyStatefulRuleGroupReferencesDetails:
    out: FirewallPolicyStatefulRuleGroupReferencesDetails = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    return out
