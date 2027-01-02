"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentFilterGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_trigger_logical_operator
    import capo_customer_profiles.types.intent_filter_conditions


class IntentFilterGroup(TypedDict, closed=True):
    conditions: (
        "capo_customer_profiles.types.intent_filter_conditions.IntentFilterConditions"
    )
    """<p>A list of intent conditions. You can specify up to 5 conditions, and each intent type can appear at most once in a group.</p>"""
    logical_operator: "capo_customer_profiles.types.event_trigger_logical_operator.EventTriggerLogicalOperator"
    """<p>The operator used to combine the conditions in the group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterGroup) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_filter_conditions

    out["Conditions"] = (
        capo_customer_profiles.types.intent_filter_conditions._serialize_json(
            value["conditions"]
        )
    )
    import capo_customer_profiles.types.event_trigger_logical_operator

    out["LogicalOperator"] = (
        capo_customer_profiles.types.event_trigger_logical_operator._serialize_json(
            value["logical_operator"]
        )
    )
    return out


def _deserialize_json(data: dict) -> IntentFilterGroup:
    out: IntentFilterGroup = {}  # type: ignore[typeddict-item]
    if data.get("Conditions") is not None:
        import capo_customer_profiles.types.intent_filter_conditions

        out["conditions"] = (
            capo_customer_profiles.types.intent_filter_conditions._deserialize_json(
                data["Conditions"]
            )
        )
    else:
        out["conditions"] = []
    if data.get("LogicalOperator") is not None:
        import capo_customer_profiles.types.event_trigger_logical_operator

        out["logical_operator"] = (
            capo_customer_profiles.types.event_trigger_logical_operator._deserialize_json(
                data["LogicalOperator"]
            )
        )
    else:
        import typing

        out["logical_operator"] = typing.cast(
            "capo_customer_profiles.types.event_trigger_logical_operator.EventTriggerLogicalOperator",
            "",
        )
    return out
