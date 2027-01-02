"""Generated from Smithy shape ``com.amazonaws.licensemanager#ScriptRuleStatementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.script_rule_statement

ScriptRuleStatementList: TypeAlias = list[
    "capo_license_manager.types.script_rule_statement.ScriptRuleStatement"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScriptRuleStatementList) -> list:
    import capo_license_manager.types.script_rule_statement

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.script_rule_statement._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ScriptRuleStatementList:
    import capo_license_manager.types.script_rule_statement

    out: ScriptRuleStatementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.script_rule_statement._deserialize_aws_json_1_1(
                item
            )
        )
    return out
