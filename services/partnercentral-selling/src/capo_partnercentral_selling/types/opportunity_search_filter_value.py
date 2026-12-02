"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchFilterValue``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_selling.errors import DeserializationError, SerializationError
from capo_partnercentral_selling.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.opportunity_search_filter_values
    import capo_partnercentral_selling.types.search_filter_value


class OpportunitySearchFilterValueStringValueMember(TypedDict, closed=True):
    StringValue: (
        "capo_partnercentral_selling.types.search_filter_value.SearchFilterValue"
    )


class OpportunitySearchFilterValueStringListValueMember(TypedDict, closed=True):
    StringListValue: "capo_partnercentral_selling.types.opportunity_search_filter_values.OpportunitySearchFilterValues"


class OpportunitySearchFilterValueLongValueMember(TypedDict, closed=True):
    LongValue: "int"


class OpportunitySearchFilterValueDoubleValueMember(TypedDict, closed=True):
    DoubleValue: "float"


class OpportunitySearchFilterValueDateValueMember(TypedDict, closed=True):
    DateValue: "capo_partnercentral_selling.types.date_time.DateTime"


OpportunitySearchFilterValue: TypeAlias = (
    OpportunitySearchFilterValueStringValueMember
    | OpportunitySearchFilterValueStringListValueMember
    | OpportunitySearchFilterValueLongValueMember
    | OpportunitySearchFilterValueDoubleValueMember
    | OpportunitySearchFilterValueDateValueMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchFilterValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OpportunitySearchFilterValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "StringValue" in value:
        return {"StringValue": value["StringValue"]}
    elif "StringListValue" in value:
        import capo_partnercentral_selling.types.opportunity_search_filter_values

        return {
            "StringListValue": capo_partnercentral_selling.types.opportunity_search_filter_values.serialize_aws_json_1_0(
                value["StringListValue"]
            )
        }
    elif "LongValue" in value:
        return {"LongValue": value["LongValue"]}
    elif "DoubleValue" in value:
        return {
            "DoubleValue": (
                "NaN"
                if value["DoubleValue"] != value["DoubleValue"]
                else "Infinity"
                if value["DoubleValue"] == float("inf")
                else "-Infinity"
                if value["DoubleValue"] == float("-inf")
                else value["DoubleValue"]
            )
        }
    elif "DateValue" in value:
        import capo_partnercentral_selling.types.date_time

        return {
            "DateValue": capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
                value["DateValue"]
            )
        }
    else:
        raise SerializationError("OpportunitySearchFilterValue: no variant present")


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchFilterValue:
    if data.get("StringValue") is not None:
        return {"StringValue": data["StringValue"]}
    elif data.get("StringListValue") is not None:
        import capo_partnercentral_selling.types.opportunity_search_filter_values

        return {
            "StringListValue": capo_partnercentral_selling.types.opportunity_search_filter_values.deserialize_aws_json_1_0(
                data["StringListValue"]
            )
        }
    elif data.get("LongValue") is not None:
        return {"LongValue": data["LongValue"]}
    elif data.get("DoubleValue") is not None:
        return {"DoubleValue": float(data["DoubleValue"])}
    elif data.get("DateValue") is not None:
        import capo_partnercentral_selling.types.date_time

        return {
            "DateValue": capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["DateValue"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "OpportunitySearchFilterValue: no recognized variant key"
        )


def redact_sensitive(value: OpportunitySearchFilterValue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "StringValue" in value:
        out["StringValue"] = "*** Sensitive Data Redacted ***"
    if "StringListValue" in value:
        import capo_partnercentral_selling.types.opportunity_search_filter_values

        out["StringListValue"] = (
            capo_partnercentral_selling.types.opportunity_search_filter_values.redact_sensitive(
                value["StringListValue"]
            )
        )
    return out
