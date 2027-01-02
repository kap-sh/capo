"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfRuleResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.rule_result

ListOfRuleResults: TypeAlias = list["capo_frauddetector.types.rule_result.RuleResult"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfRuleResults:
    import capo_frauddetector.types.rule_result

    out: ListOfRuleResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.rule_result._deserialize_aws_json_1_1(item))
    return out
