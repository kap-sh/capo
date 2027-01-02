"""Generated from Smithy shape ``com.amazonaws.pinpoint#Condition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.list_of_simple_condition
    import capo_pinpoint.types.operator


class Condition(TypedDict, closed=True):
    conditions: NotRequired[
        "capo_pinpoint.types.list_of_simple_condition.ListOfSimpleCondition"
    ]
    """<p>The conditions to evaluate for the activity.</p>"""
    operator: NotRequired["capo_pinpoint.types.operator.Operator"]
    """<p>Specifies how to handle multiple conditions for the activity. For example, if you specify two conditions for an activity, whether both or only one of the conditions must be met for the activity to be performed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Condition) -> dict:
    out: dict = {}
    if "conditions" in value:
        import capo_pinpoint.types.list_of_simple_condition

        out["Conditions"] = (
            capo_pinpoint.types.list_of_simple_condition._serialize_json(
                value["conditions"]
            )
        )
    if "operator" in value:
        import capo_pinpoint.types.operator

        out["Operator"] = capo_pinpoint.types.operator._serialize_json(
            value["operator"]
        )
    return out


def _deserialize_json(data: dict) -> Condition:
    out: Condition = {}  # type: ignore[typeddict-item]
    if data.get("Conditions") is not None:
        import capo_pinpoint.types.list_of_simple_condition

        out["conditions"] = (
            capo_pinpoint.types.list_of_simple_condition._deserialize_json(
                data["Conditions"]
            )
        )
    if data.get("Operator") is not None:
        import capo_pinpoint.types.operator

        out["operator"] = capo_pinpoint.types.operator._deserialize_json(
            data["Operator"]
        )
    return out
