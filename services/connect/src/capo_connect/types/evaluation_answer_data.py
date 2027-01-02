"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationAnswerData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError, SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.boolean
    import capo_connect.types.evaluation_answer_data_numeric_value
    import capo_connect.types.evaluation_answer_data_string_value
    import capo_connect.types.evaluation_answer_data_string_value_list
    import capo_connect.types.iso8601_datetime


class EvaluationAnswerDataStringValueMember(TypedDict, closed=True):
    StringValue: "capo_connect.types.evaluation_answer_data_string_value.EvaluationAnswerDataStringValue"


class EvaluationAnswerDataNumericValueMember(TypedDict, closed=True):
    NumericValue: "capo_connect.types.evaluation_answer_data_numeric_value.EvaluationAnswerDataNumericValue"


class EvaluationAnswerDataStringValuesMember(TypedDict, closed=True):
    StringValues: "capo_connect.types.evaluation_answer_data_string_value_list.EvaluationAnswerDataStringValueList"


class EvaluationAnswerDataDateTimeValueMember(TypedDict, closed=True):
    DateTimeValue: "capo_connect.types.iso8601_datetime.ISO8601Datetime"


class EvaluationAnswerDataNotApplicableMember(TypedDict, closed=True):
    NotApplicable: "capo_connect.types.boolean.Boolean"


EvaluationAnswerData: TypeAlias = (
    EvaluationAnswerDataStringValueMember
    | EvaluationAnswerDataNumericValueMember
    | EvaluationAnswerDataStringValuesMember
    | EvaluationAnswerDataDateTimeValueMember
    | EvaluationAnswerDataNotApplicableMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationAnswerData) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationAnswerData: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StringValue" in value:
        return {"StringValue": value["StringValue"]}
    elif "NumericValue" in value:
        return {
            "NumericValue": (
                "NaN"
                if value["NumericValue"] != value["NumericValue"]
                else "Infinity"
                if value["NumericValue"] == float("inf")
                else "-Infinity"
                if value["NumericValue"] == float("-inf")
                else value["NumericValue"]
            )
        }
    elif "StringValues" in value:
        import capo_connect.types.evaluation_answer_data_string_value_list

        return {
            "StringValues": capo_connect.types.evaluation_answer_data_string_value_list._serialize_json(
                value["StringValues"]
            )
        }
    elif "DateTimeValue" in value:
        return {"DateTimeValue": value["DateTimeValue"]}
    elif "NotApplicable" in value:
        return {"NotApplicable": value["NotApplicable"]}
    else:
        raise SerializationError("EvaluationAnswerData: no variant present")


def _deserialize_json(data: dict) -> EvaluationAnswerData:
    if data.get("StringValue") is not None:
        return {"StringValue": data["StringValue"]}
    elif data.get("NumericValue") is not None:
        return {"NumericValue": float(data["NumericValue"])}
    elif data.get("StringValues") is not None:
        import capo_connect.types.evaluation_answer_data_string_value_list

        return {
            "StringValues": capo_connect.types.evaluation_answer_data_string_value_list._deserialize_json(
                data["StringValues"]
            )
        }
    elif data.get("DateTimeValue") is not None:
        return {"DateTimeValue": data["DateTimeValue"]}
    elif data.get("NotApplicable") is not None:
        return {"NotApplicable": data["NotApplicable"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EvaluationAnswerData: no recognized variant key")
