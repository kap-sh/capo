"""Generated from Smithy shape ``com.amazonaws.ssm#NodeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.node_filter_key
    import capo_ssm.types.node_filter_operator_type
    import capo_ssm.types.node_filter_value_list


class NodeFilter(TypedDict, closed=True):
    key: "capo_ssm.types.node_filter_key.NodeFilterKey"
    """<p>The name of the filter.</p>"""
    values: "capo_ssm.types.node_filter_value_list.NodeFilterValueList"
    """<p>A filter value supported by the specified key. For example, for the key <code>PlatformType</code>, supported values include <code>Linux</code> and <code>Windows</code>.</p>"""
    type: NotRequired["capo_ssm.types.node_filter_operator_type.NodeFilterOperatorType"]
    """<p>The type of filter operator.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NodeFilter) -> dict:
    out: dict = {}
    import capo_ssm.types.node_filter_key

    out["Key"] = capo_ssm.types.node_filter_key._serialize_aws_json_1_1(value["key"])
    import capo_ssm.types.node_filter_value_list

    out["Values"] = capo_ssm.types.node_filter_value_list._serialize_aws_json_1_1(
        value["values"]
    )
    if "type" in value:
        import capo_ssm.types.node_filter_operator_type

        out["Type"] = capo_ssm.types.node_filter_operator_type._serialize_aws_json_1_1(
            value["type"]
        )
    return out
