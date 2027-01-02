"""Generated from Smithy shape ``com.amazonaws.inspector#RuleNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.rule_name

RuleNameList: TypeAlias = list["capo_inspector.types.rule_name.RuleName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RuleNameList) -> list:
    return list(value)
