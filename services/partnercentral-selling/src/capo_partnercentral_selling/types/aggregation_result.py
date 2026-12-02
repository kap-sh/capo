"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AggregationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregatable_field_list
    import capo_partnercentral_selling.types.bucket_list


class AggregationResult(TypedDict, closed=True):
    group_by: "capo_partnercentral_selling.types.aggregatable_field_list.AggregatableFieldList"
    """<p>The field that the customer accounts are grouped by.</p>"""
    buckets: "capo_partnercentral_selling.types.bucket_list.BucketList"
    """<p>The groups of customer accounts, one for each value of the field, with the number of accounts in each group.</p>"""
    other_count: "int"
    """<p>The number of customer accounts that have a value not included in <code>Buckets</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AggregationResult) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.aggregatable_field_list

    out["GroupBy"] = (
        capo_partnercentral_selling.types.aggregatable_field_list.serialize_aws_json_1_0(
            value["group_by"]
        )
    )
    import capo_partnercentral_selling.types.bucket_list

    out["Buckets"] = (
        capo_partnercentral_selling.types.bucket_list.serialize_aws_json_1_0(
            value["buckets"]
        )
    )
    out["OtherCount"] = value["other_count"]
    return out


def deserialize_aws_json_1_0(data: dict) -> AggregationResult:
    out: AggregationResult = {}  # type: ignore[typeddict-item]
    if data.get("GroupBy") is not None:
        import capo_partnercentral_selling.types.aggregatable_field_list

        out["group_by"] = (
            capo_partnercentral_selling.types.aggregatable_field_list.deserialize_aws_json_1_0(
                data["GroupBy"]
            )
        )
    else:
        out["group_by"] = []
    if data.get("Buckets") is not None:
        import capo_partnercentral_selling.types.bucket_list

        out["buckets"] = (
            capo_partnercentral_selling.types.bucket_list.deserialize_aws_json_1_0(
                data["Buckets"]
            )
        )
    else:
        out["buckets"] = []
    if data.get("OtherCount") is not None:
        out["other_count"] = data["OtherCount"]
    else:
        out["other_count"] = 0
    return out
