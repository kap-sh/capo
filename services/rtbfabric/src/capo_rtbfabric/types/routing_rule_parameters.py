"""Generated from Smithy shape ``com.amazonaws.rtbfabric#RoutingRuleParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_rtbfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_rtbfabric.types.rule_condition
    import capo_rtbfabric.types.rule_priority


class RoutingRuleParameters(TypedDict, closed=True):
    priority: "capo_rtbfabric.types.rule_priority.RulePriority"
    conditions: "capo_rtbfabric.types.rule_condition.RuleCondition"


# --- restJson1 ser/de ---
def serialize_json(value: RoutingRuleParameters) -> dict:
    out: dict = {}
    out["priority"] = value["priority"]
    import capo_rtbfabric.types.rule_condition

    out["conditions"] = capo_rtbfabric.types.rule_condition.serialize_json(
        value["conditions"]
    )
    return out


def deserialize_json(data: dict) -> RoutingRuleParameters:
    out: RoutingRuleParameters = {}  # type: ignore[typeddict-item]
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    else:
        out["priority"] = 0
    if data.get("conditions") is not None:
        import capo_rtbfabric.types.rule_condition

        out["conditions"] = capo_rtbfabric.types.rule_condition.deserialize_json(
            data["conditions"]
        )
    else:
        raise DeserializationError("RoutingRuleParameters.conditions required")
    return out
