"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_customer_profiles.errors import DeserializationError

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent
    import capo_customer_profiles.types.intent_filter_comparison_operator
    import capo_customer_profiles.types.intent_filter_values


class IntentFilterCondition(TypedDict, closed=True):
    intent: "capo_customer_profiles.types.intent.Intent"
    """<p>The intent to evaluate.</p>"""
    comparison_operator: "capo_customer_profiles.types.intent_filter_comparison_operator.IntentFilterComparisonOperator"
    """<p>The operator used to compare the intent against the values. For <code>PRICE_SENSITIVITY</code> and <code>UPGRADE_UPSELL_PROPENSITY</code>, use <code>INCLUSIVE</code>, <code>EXCLUSIVE</code>, <code>EQUAL</code>, <code>GREATER_THAN</code>, <code>GREATER_THAN_OR_EQUAL</code>, <code>LESS_THAN</code>, or <code>LESS_THAN_OR_EQUAL</code>. For <code>LAST_SEARCH_INTENT</code>, use <code>CONTAINS</code>.</p>"""
    values: "capo_customer_profiles.types.intent_filter_values.IntentFilterValues"
    """<p>A list of values used for comparison. For <code>PRICE_SENSITIVITY</code> and <code>UPGRADE_UPSELL_PROPENSITY</code>, specify exactly one value, <code>HIGH</code> or <code>LOW</code>. For <code>LAST_SEARCH_INTENT</code>, specify up to 10 search phrases. The condition is met if the last search intent of the profile contains any of the phrases.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterCondition) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent

    out["Intent"] = capo_customer_profiles.types.intent._serialize_json(value["intent"])
    import capo_customer_profiles.types.intent_filter_comparison_operator

    out["ComparisonOperator"] = (
        capo_customer_profiles.types.intent_filter_comparison_operator._serialize_json(
            value["comparison_operator"]
        )
    )
    import capo_customer_profiles.types.intent_filter_values

    out["Values"] = capo_customer_profiles.types.intent_filter_values._serialize_json(
        value["values"]
    )
    return out


def _deserialize_json(data: dict) -> IntentFilterCondition:
    out: IntentFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("Intent") is not None:
        import capo_customer_profiles.types.intent

        out["intent"] = capo_customer_profiles.types.intent._deserialize_json(
            data["Intent"]
        )
    else:
        raise DeserializationError("IntentFilterCondition.intent required")
    if data.get("ComparisonOperator") is not None:
        import capo_customer_profiles.types.intent_filter_comparison_operator

        out["comparison_operator"] = (
            capo_customer_profiles.types.intent_filter_comparison_operator._deserialize_json(
                data["ComparisonOperator"]
            )
        )
    else:
        import typing

        out["comparison_operator"] = typing.cast(
            "capo_customer_profiles.types.intent_filter_comparison_operator.IntentFilterComparisonOperator",
            "",
        )
    if data.get("Values") is not None:
        import capo_customer_profiles.types.intent_filter_values

        out["values"] = (
            capo_customer_profiles.types.intent_filter_values._deserialize_json(
                data["Values"]
            )
        )
    else:
        out["values"] = []
    return out
