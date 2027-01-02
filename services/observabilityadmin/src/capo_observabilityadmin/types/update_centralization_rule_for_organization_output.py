"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#UpdateCentralizationRuleForOrganizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_arn


class UpdateCentralizationRuleForOrganizationOutput(TypedDict, closed=True):
    rule_arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the updated organization centralization rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateCentralizationRuleForOrganizationOutput:
    out: UpdateCentralizationRuleForOrganizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    return out
