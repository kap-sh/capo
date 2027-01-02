"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_filter_key
    import capo_ssm.types.ops_item_filter_operator
    import capo_ssm.types.ops_item_filter_values


class OpsItemFilter(TypedDict, closed=True):
    key: "capo_ssm.types.ops_item_filter_key.OpsItemFilterKey"
    """<p>The name of the filter.</p>"""
    values: "capo_ssm.types.ops_item_filter_values.OpsItemFilterValues"
    """<p>The filter value.</p>"""
    operator: "capo_ssm.types.ops_item_filter_operator.OpsItemFilterOperator"
    """<p>The operator used by the filter call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemFilter) -> dict:
    out: dict = {}
    import capo_ssm.types.ops_item_filter_key

    out["Key"] = capo_ssm.types.ops_item_filter_key._serialize_aws_json_1_1(
        value["key"]
    )
    import capo_ssm.types.ops_item_filter_values

    out["Values"] = capo_ssm.types.ops_item_filter_values._serialize_aws_json_1_1(
        value["values"]
    )
    import capo_ssm.types.ops_item_filter_operator

    out["Operator"] = capo_ssm.types.ops_item_filter_operator._serialize_aws_json_1_1(
        value["operator"]
    )
    return out
