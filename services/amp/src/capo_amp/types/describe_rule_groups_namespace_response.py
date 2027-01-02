"""Generated from Smithy shape ``com.amazonaws.amp#DescribeRuleGroupsNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amp.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amp.types.rule_groups_namespace_description


class DescribeRuleGroupsNamespaceResponse(TypedDict, closed=True):
    rule_groups_namespace: "capo_amp.types.rule_groups_namespace_description.RuleGroupsNamespaceDescription"
    """<p>The information about the rule groups namespace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRuleGroupsNamespaceResponse:
    out: DescribeRuleGroupsNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ruleGroupsNamespace") is not None:
        import capo_amp.types.rule_groups_namespace_description

        out["rule_groups_namespace"] = (
            capo_amp.types.rule_groups_namespace_description._deserialize_json(
                data["ruleGroupsNamespace"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeRuleGroupsNamespaceResponse.rule_groups_namespace required"
        )
    return out
