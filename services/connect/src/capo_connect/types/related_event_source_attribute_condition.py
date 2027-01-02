"""Generated from Smithy shape ``com.amazonaws.connect#RelatedEventSourceAttributeCondition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError, SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.metric_filter_boolean_condition
    import capo_connect.types.metric_filter_number_condition
    import capo_connect.types.metric_filter_string_condition


class RelatedEventSourceAttributeConditionNumberConditionMember(TypedDict, closed=True):
    NumberCondition: (
        "capo_connect.types.metric_filter_number_condition.MetricFilterNumberCondition"
    )


class RelatedEventSourceAttributeConditionStringConditionMember(TypedDict, closed=True):
    StringCondition: (
        "capo_connect.types.metric_filter_string_condition.MetricFilterStringCondition"
    )


class RelatedEventSourceAttributeConditionBooleanConditionMember(
    TypedDict, closed=True
):
    BooleanCondition: "capo_connect.types.metric_filter_boolean_condition.MetricFilterBooleanCondition"


RelatedEventSourceAttributeCondition: TypeAlias = (
    RelatedEventSourceAttributeConditionNumberConditionMember
    | RelatedEventSourceAttributeConditionStringConditionMember
    | RelatedEventSourceAttributeConditionBooleanConditionMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedEventSourceAttributeCondition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RelatedEventSourceAttributeCondition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "NumberCondition" in value:
        import capo_connect.types.metric_filter_number_condition

        return {
            "NumberCondition": capo_connect.types.metric_filter_number_condition._serialize_json(
                value["NumberCondition"]
            )
        }
    elif "StringCondition" in value:
        import capo_connect.types.metric_filter_string_condition

        return {
            "StringCondition": capo_connect.types.metric_filter_string_condition._serialize_json(
                value["StringCondition"]
            )
        }
    elif "BooleanCondition" in value:
        import capo_connect.types.metric_filter_boolean_condition

        return {
            "BooleanCondition": capo_connect.types.metric_filter_boolean_condition._serialize_json(
                value["BooleanCondition"]
            )
        }
    else:
        raise SerializationError(
            "RelatedEventSourceAttributeCondition: no variant present"
        )


def _deserialize_json(data: dict) -> RelatedEventSourceAttributeCondition:
    if data.get("NumberCondition") is not None:
        import capo_connect.types.metric_filter_number_condition

        return {
            "NumberCondition": capo_connect.types.metric_filter_number_condition._deserialize_json(
                data["NumberCondition"]
            )
        }
    elif data.get("StringCondition") is not None:
        import capo_connect.types.metric_filter_string_condition

        return {
            "StringCondition": capo_connect.types.metric_filter_string_condition._deserialize_json(
                data["StringCondition"]
            )
        }
    elif data.get("BooleanCondition") is not None:
        import capo_connect.types.metric_filter_boolean_condition

        return {
            "BooleanCondition": capo_connect.types.metric_filter_boolean_condition._deserialize_json(
                data["BooleanCondition"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RelatedEventSourceAttributeCondition: no recognized variant key"
        )
