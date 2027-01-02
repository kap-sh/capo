"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentFilterDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_trigger_logical_operator
    import capo_customer_profiles.types.intent_filter_groups


class IntentFilterDefinition(TypedDict, closed=True):
    groups: "capo_customer_profiles.types.intent_filter_groups.IntentFilterGroups"
    """<p>A list of groups of intent conditions. Only one group is supported.</p>"""
    logical_operator: "capo_customer_profiles.types.event_trigger_logical_operator.EventTriggerLogicalOperator"
    """<p>The operator used to combine the groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterDefinition) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_filter_groups

    out["Groups"] = capo_customer_profiles.types.intent_filter_groups._serialize_json(
        value["groups"]
    )
    import capo_customer_profiles.types.event_trigger_logical_operator

    out["LogicalOperator"] = (
        capo_customer_profiles.types.event_trigger_logical_operator._serialize_json(
            value["logical_operator"]
        )
    )
    return out


def _deserialize_json(data: dict) -> IntentFilterDefinition:
    out: IntentFilterDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_customer_profiles.types.intent_filter_groups

        out["groups"] = (
            capo_customer_profiles.types.intent_filter_groups._deserialize_json(
                data["Groups"]
            )
        )
    else:
        out["groups"] = []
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
