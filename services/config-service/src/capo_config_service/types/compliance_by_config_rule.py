"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceByConfigRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance
    import capo_config_service.types.string_with_char_limit64


class ComplianceByConfigRule(TypedDict, closed=True):
    config_rule_name: NotRequired[
        "capo_config_service.types.string_with_char_limit64.StringWithCharLimit64"
    ]
    """<p>The name of the Config rule.</p>"""
    compliance: NotRequired["capo_config_service.types.compliance.Compliance"]
    """<p>Indicates whether the Config rule is compliant.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ComplianceByConfigRule:
    out: ComplianceByConfigRule = {}  # type: ignore[typeddict-item]
    if data.get("ConfigRuleName") is not None:
        out["config_rule_name"] = data["ConfigRuleName"]
    if data.get("Compliance") is not None:
        import capo_config_service.types.compliance

        out["compliance"] = (
            capo_config_service.types.compliance._deserialize_aws_json_1_1(
                data["Compliance"]
            )
        )
    return out
