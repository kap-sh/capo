"""Generated from Smithy shape ``com.amazonaws.licensemanager#OrRuleStatement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.matching_rule_statement_list
    import capo_license_manager.types.script_rule_statement_list


class OrRuleStatement(TypedDict, closed=True):
    matching_rule_statements: NotRequired[
        "capo_license_manager.types.matching_rule_statement_list.MatchingRuleStatementList"
    ]
    """<p>Matching rule statements.</p>"""
    script_rule_statements: NotRequired[
        "capo_license_manager.types.script_rule_statement_list.ScriptRuleStatementList"
    ]
    """<p>Script rule statements.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrRuleStatement) -> dict:
    out: dict = {}
    if "matching_rule_statements" in value:
        import capo_license_manager.types.matching_rule_statement_list

        out["MatchingRuleStatements"] = (
            capo_license_manager.types.matching_rule_statement_list._serialize_aws_json_1_1(
                value["matching_rule_statements"]
            )
        )
    if "script_rule_statements" in value:
        import capo_license_manager.types.script_rule_statement_list

        out["ScriptRuleStatements"] = (
            capo_license_manager.types.script_rule_statement_list._serialize_aws_json_1_1(
                value["script_rule_statements"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OrRuleStatement:
    out: OrRuleStatement = {}  # type: ignore[typeddict-item]
    if data.get("MatchingRuleStatements") is not None:
        import capo_license_manager.types.matching_rule_statement_list

        out["matching_rule_statements"] = (
            capo_license_manager.types.matching_rule_statement_list._deserialize_aws_json_1_1(
                data["MatchingRuleStatements"]
            )
        )
    if data.get("ScriptRuleStatements") is not None:
        import capo_license_manager.types.script_rule_statement_list

        out["script_rule_statements"] = (
            capo_license_manager.types.script_rule_statement_list._deserialize_aws_json_1_1(
                data["ScriptRuleStatements"]
            )
        )
    return out
