"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#RuleEvaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.simple_rule_evaluation


class RuleEvaluation(TypedDict, closed=True):
    simple_rule_evaluation: NotRequired[
        "capo_iot_events_data.types.simple_rule_evaluation.SimpleRuleEvaluation"
    ]
    """<p>Information needed to compare two values with a comparison operator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuleEvaluation:
    out: RuleEvaluation = {}  # type: ignore[typeddict-item]
    if data.get("simpleRuleEvaluation") is not None:
        import capo_iot_events_data.types.simple_rule_evaluation

        out["simple_rule_evaluation"] = (
            capo_iot_events_data.types.simple_rule_evaluation._deserialize_json(
                data["simpleRuleEvaluation"]
            )
        )
    return out
