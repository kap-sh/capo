"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#CreateRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.actions
    import capo_elastic_load_balancing_v2.types.listener_arn
    import capo_elastic_load_balancing_v2.types.rule_condition_list
    import capo_elastic_load_balancing_v2.types.rule_priority
    import capo_elastic_load_balancing_v2.types.rule_transform_list
    import capo_elastic_load_balancing_v2.types.tag_list


class CreateRuleInput(TypedDict, closed=True):
    listener_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.listener_arn.ListenerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the listener.</p>"""
    conditions: NotRequired[
        "capo_elastic_load_balancing_v2.types.rule_condition_list.RuleConditionList"
    ]
    """<p>The conditions.</p>"""
    priority: NotRequired[
        "capo_elastic_load_balancing_v2.types.rule_priority.RulePriority"
    ]
    """<p>The rule priority. A listener can't have multiple rules with the same priority.</p>"""
    actions: NotRequired["capo_elastic_load_balancing_v2.types.actions.Actions"]
    """<p>The actions.</p>"""
    tags: NotRequired["capo_elastic_load_balancing_v2.types.tag_list.TagList"]
    """<p>The tags to assign to the rule.</p>"""
    transforms: NotRequired[
        "capo_elastic_load_balancing_v2.types.rule_transform_list.RuleTransformList"
    ]
    """<p>The transforms to apply to requests that match this rule. You can add one host header rewrite transform and one URL rewrite transform.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateRuleInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "listener_arn" in value:
        pairs.append((f"{key_prefix}ListenerArn", str(value["listener_arn"])))
    if "conditions" in value:
        import capo_elastic_load_balancing_v2.types.rule_condition_list

        capo_elastic_load_balancing_v2.types.rule_condition_list._serialize_query(
            value["conditions"], pairs, f"{key_prefix}Conditions"
        )
    if "priority" in value:
        pairs.append((f"{key_prefix}Priority", str(value["priority"])))
    if "actions" in value:
        import capo_elastic_load_balancing_v2.types.actions

        capo_elastic_load_balancing_v2.types.actions._serialize_query(
            value["actions"], pairs, f"{key_prefix}Actions"
        )
    if "tags" in value:
        import capo_elastic_load_balancing_v2.types.tag_list

        capo_elastic_load_balancing_v2.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "transforms" in value:
        import capo_elastic_load_balancing_v2.types.rule_transform_list

        capo_elastic_load_balancing_v2.types.rule_transform_list._serialize_query(
            value["transforms"], pairs, f"{key_prefix}Transforms"
        )
