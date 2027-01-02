"""Generated from Smithy shape ``com.amazonaws.dax#Parameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.change_type
    import capo_dax.types.is_modifiable
    import capo_dax.types.node_type_specific_value_list
    import capo_dax.types.parameter_type
    import capo_dax.types.string


class Parameter(TypedDict, closed=True):
    parameter_name: NotRequired["capo_dax.types.string.String"]
    """<p>The name of the parameter.</p>"""
    parameter_type: NotRequired["capo_dax.types.parameter_type.ParameterType"]
    """<p>Determines whether the parameter can be applied to any nodes, or only nodes of a particular type.</p>"""
    parameter_value: NotRequired["capo_dax.types.string.String"]
    """<p>The value for the parameter.</p>"""
    node_type_specific_values: NotRequired[
        "capo_dax.types.node_type_specific_value_list.NodeTypeSpecificValueList"
    ]
    """<p>A list of node types, and specific parameter values for each node.</p>"""
    description: NotRequired["capo_dax.types.string.String"]
    """<p>A description of the parameter</p>"""
    source: NotRequired["capo_dax.types.string.String"]
    """<p>How the parameter is defined. For example, <code>system</code> denotes a system-defined parameter.</p>"""
    data_type: NotRequired["capo_dax.types.string.String"]
    """<p>The data type of the parameter. For example, <code>integer</code>:</p>"""
    allowed_values: NotRequired["capo_dax.types.string.String"]
    """<p>A range of values within which the parameter can be set.</p>"""
    is_modifiable: NotRequired["capo_dax.types.is_modifiable.IsModifiable"]
    """<p>Whether the customer is allowed to modify the parameter.</p>"""
    change_type: NotRequired["capo_dax.types.change_type.ChangeType"]
    """<p>The conditions under which changes to this parameter can be applied. For example, <code>requires-reboot</code> indicates that a new value for this parameter will only take effect if a node is rebooted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Parameter:
    out: Parameter = {}  # type: ignore[typeddict-item]
    if data.get("ParameterName") is not None:
        out["parameter_name"] = data["ParameterName"]
    if data.get("ParameterType") is not None:
        import capo_dax.types.parameter_type

        out["parameter_type"] = capo_dax.types.parameter_type._deserialize_aws_json_1_1(
            data["ParameterType"]
        )
    if data.get("ParameterValue") is not None:
        out["parameter_value"] = data["ParameterValue"]
    if data.get("NodeTypeSpecificValues") is not None:
        import capo_dax.types.node_type_specific_value_list

        out["node_type_specific_values"] = (
            capo_dax.types.node_type_specific_value_list._deserialize_aws_json_1_1(
                data["NodeTypeSpecificValues"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Source") is not None:
        out["source"] = data["Source"]
    if data.get("DataType") is not None:
        out["data_type"] = data["DataType"]
    if data.get("AllowedValues") is not None:
        out["allowed_values"] = data["AllowedValues"]
    if data.get("IsModifiable") is not None:
        import capo_dax.types.is_modifiable

        out["is_modifiable"] = capo_dax.types.is_modifiable._deserialize_aws_json_1_1(
            data["IsModifiable"]
        )
    if data.get("ChangeType") is not None:
        import capo_dax.types.change_type

        out["change_type"] = capo_dax.types.change_type._deserialize_aws_json_1_1(
            data["ChangeType"]
        )
    return out
