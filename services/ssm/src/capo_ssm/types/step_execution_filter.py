"""Generated from Smithy shape ``com.amazonaws.ssm#StepExecutionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.step_execution_filter_key
    import capo_ssm.types.step_execution_filter_value_list


class StepExecutionFilter(TypedDict, closed=True):
    key: "capo_ssm.types.step_execution_filter_key.StepExecutionFilterKey"
    """<p>One or more keys to limit the results.</p>"""
    values: (
        "capo_ssm.types.step_execution_filter_value_list.StepExecutionFilterValueList"
    )
    """<p>The values of the filter key.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepExecutionFilter) -> dict:
    out: dict = {}
    import capo_ssm.types.step_execution_filter_key

    out["Key"] = capo_ssm.types.step_execution_filter_key._serialize_aws_json_1_1(
        value["key"]
    )
    import capo_ssm.types.step_execution_filter_value_list

    out["Values"] = (
        capo_ssm.types.step_execution_filter_value_list._serialize_aws_json_1_1(
            value["values"]
        )
    )
    return out
