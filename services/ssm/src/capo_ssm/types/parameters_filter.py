"""Generated from Smithy shape ``com.amazonaws.ssm#ParametersFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.parameters_filter_key
    import capo_ssm.types.parameters_filter_value_list


class ParametersFilter(TypedDict, closed=True):
    key: "capo_ssm.types.parameters_filter_key.ParametersFilterKey"
    """<p>The name of the filter.</p>"""
    values: "capo_ssm.types.parameters_filter_value_list.ParametersFilterValueList"
    """<p>The filter values.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParametersFilter) -> dict:
    out: dict = {}
    import capo_ssm.types.parameters_filter_key

    out["Key"] = capo_ssm.types.parameters_filter_key._serialize_aws_json_1_1(
        value["key"]
    )
    import capo_ssm.types.parameters_filter_value_list

    out["Values"] = capo_ssm.types.parameters_filter_value_list._serialize_aws_json_1_1(
        value["values"]
    )
    return out
