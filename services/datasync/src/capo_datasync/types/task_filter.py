"""Generated from Smithy shape ``com.amazonaws.datasync#TaskFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.filter_values
    import capo_datasync.types.operator
    import capo_datasync.types.task_filter_name


class TaskFilter(TypedDict, closed=True):
    name: "capo_datasync.types.task_filter_name.TaskFilterName"
    """<p>The name of the filter being used. Each API call supports a list of filters that are available for it. For example, <code>LocationId</code> for <code>ListTasks</code>.</p>"""
    values: "capo_datasync.types.filter_values.FilterValues"
    """<p>The values that you want to filter for. For example, you might want to display only tasks for a specific destination location.</p>"""
    operator: "capo_datasync.types.operator.Operator"
    """<p>The operator that is used to compare filter values (for example, <code>Equals</code> or <code>Contains</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskFilter) -> dict:
    out: dict = {}
    import capo_datasync.types.task_filter_name

    out["Name"] = capo_datasync.types.task_filter_name._serialize_aws_json_1_1(
        value["name"]
    )
    import capo_datasync.types.filter_values

    out["Values"] = capo_datasync.types.filter_values._serialize_aws_json_1_1(
        value["values"]
    )
    import capo_datasync.types.operator

    out["Operator"] = capo_datasync.types.operator._serialize_aws_json_1_1(
        value["operator"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TaskFilter) -> dict:
    out: dict = {}
    import capo_datasync.types.task_filter_name

    out["Name"] = capo_datasync.types.task_filter_name._serialize_cbor(value["name"])
    import capo_datasync.types.filter_values

    out["Values"] = capo_datasync.types.filter_values._serialize_cbor(value["values"])
    import capo_datasync.types.operator

    out["Operator"] = capo_datasync.types.operator._serialize_cbor(value["operator"])
    return out
