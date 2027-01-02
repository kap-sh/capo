"""Generated from Smithy shape ``com.amazonaws.configservice#PutOrganizationConfigRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.string_with_char_limit256


class PutOrganizationConfigRuleResponse(TypedDict, closed=True):
    organization_config_rule_arn: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>The Amazon Resource Name (ARN) of an organization Config rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutOrganizationConfigRuleResponse:
    out: PutOrganizationConfigRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConfigRuleArn") is not None:
        out["organization_config_rule_arn"] = data["OrganizationConfigRuleArn"]
    return out
