"""Generated from Smithy shape ``com.amazonaws.ssm#OpsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_filter_key
    import capo_ssm.types.ops_filter_operator_type
    import capo_ssm.types.ops_filter_value_list


class OpsFilter(TypedDict, closed=True):
    key: "capo_ssm.types.ops_filter_key.OpsFilterKey"
    """<p>The name of the filter.</p>"""
    values: "capo_ssm.types.ops_filter_value_list.OpsFilterValueList"
    """<p>The filter value.</p>"""
    type: NotRequired["capo_ssm.types.ops_filter_operator_type.OpsFilterOperatorType"]
    """<p>The type of filter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsFilter) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_ssm.types.ops_filter_value_list

    out["Values"] = capo_ssm.types.ops_filter_value_list._serialize_aws_json_1_1(
        value["values"]
    )
    if "type" in value:
        import capo_ssm.types.ops_filter_operator_type

        out["Type"] = capo_ssm.types.ops_filter_operator_type._serialize_aws_json_1_1(
            value["type"]
        )
    return out
