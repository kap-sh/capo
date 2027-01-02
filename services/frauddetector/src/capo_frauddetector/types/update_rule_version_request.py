"""Generated from Smithy shape ``com.amazonaws.frauddetector#UpdateRuleVersionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.description
    import capo_frauddetector.types.language
    import capo_frauddetector.types.non_empty_list_of_strings
    import capo_frauddetector.types.rule
    import capo_frauddetector.types.rule_expression
    import capo_frauddetector.types.tag_list


class UpdateRuleVersionRequest(TypedDict, closed=True):
    rule: "capo_frauddetector.types.rule.Rule"
    """<p>The rule to update.</p>"""
    description: NotRequired["capo_frauddetector.types.description.description"]
    """<p>The description.</p>"""
    expression: "capo_frauddetector.types.rule_expression.ruleExpression"
    """<p>The rule expression.</p>"""
    language: "capo_frauddetector.types.language.Language"
    """<p>The language.</p>"""
    outcomes: "capo_frauddetector.types.non_empty_list_of_strings.NonEmptyListOfStrings"
    """<p>The outcomes.</p>"""
    tags: NotRequired["capo_frauddetector.types.tag_list.tagList"]
    """<p>The tags to assign to the rule version.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateRuleVersionRequest) -> dict:
    out: dict = {}
    import capo_frauddetector.types.rule

    out["rule"] = capo_frauddetector.types.rule._serialize_aws_json_1_1(value["rule"])
    if "description" in value:
        out["description"] = value["description"]
    out["expression"] = value["expression"]
    import capo_frauddetector.types.language

    out["language"] = capo_frauddetector.types.language._serialize_aws_json_1_1(
        value["language"]
    )
    import capo_frauddetector.types.non_empty_list_of_strings

    out["outcomes"] = (
        capo_frauddetector.types.non_empty_list_of_strings._serialize_aws_json_1_1(
            value["outcomes"]
        )
    )
    if "tags" in value:
        import capo_frauddetector.types.tag_list

        out["tags"] = capo_frauddetector.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def _redact_sensitive(value: UpdateRuleVersionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "expression" in value:
        out["expression"] = "*** Sensitive Data Redacted ***"
    return out
