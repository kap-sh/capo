"""Generated from Smithy shape ``com.amazonaws.redshift#NodeConfigurationOptionsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.node_configuration_options_filter_name
    import capo_redshift.types.operator_type
    import capo_redshift.types.value_string_list


class NodeConfigurationOptionsFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_redshift.types.node_configuration_options_filter_name.NodeConfigurationOptionsFilterName"
    ]
    """<p>The name of the element to filter.</p>"""
    operator: NotRequired["capo_redshift.types.operator_type.OperatorType"]
    """<p>The filter operator. If filter Name is NodeType only the 'in' operator is supported. Provide one value to evaluate for 'eq', 'lt', 'le', 'gt', and 'ge'. Provide two values to evaluate for 'between'. Provide a list of values for 'in'.</p>"""
    values: NotRequired["capo_redshift.types.value_string_list.ValueStringList"]
    """<p>List of values. Compare Name using Operator to Values. If filter Name is NumberOfNodes, then values can range from 0 to 200. If filter Name is EstimatedDiskUtilizationPercent, then values can range from 0 to 100. For example, filter NumberOfNodes (name) GT (operator) 3 (values).</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: NodeConfigurationOptionsFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        import capo_redshift.types.node_configuration_options_filter_name

        capo_redshift.types.node_configuration_options_filter_name._serialize_query(
            value["name"], pairs, f"{key_prefix}Name"
        )
    if "operator" in value:
        import capo_redshift.types.operator_type

        capo_redshift.types.operator_type._serialize_query(
            value["operator"], pairs, f"{key_prefix}Operator"
        )
    if "values" in value:
        import capo_redshift.types.value_string_list

        capo_redshift.types.value_string_list._serialize_query(
            value["values"], pairs, f"{key_prefix}Value"
        )
