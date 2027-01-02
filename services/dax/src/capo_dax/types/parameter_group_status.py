"""Generated from Smithy shape ``com.amazonaws.dax#ParameterGroupStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.node_identifier_list
    import capo_dax.types.string


class ParameterGroupStatus(TypedDict, closed=True):
    parameter_group_name: NotRequired["capo_dax.types.string.String"]
    """<p>The name of the parameter group.</p>"""
    parameter_apply_status: NotRequired["capo_dax.types.string.String"]
    """<p>The status of parameter updates. </p>"""
    node_ids_to_reboot: NotRequired[
        "capo_dax.types.node_identifier_list.NodeIdentifierList"
    ]
    """<p>The node IDs of one or more nodes to be rebooted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ParameterGroupStatus:
    out: ParameterGroupStatus = {}  # type: ignore[typeddict-item]
    if data.get("ParameterGroupName") is not None:
        out["parameter_group_name"] = data["ParameterGroupName"]
    if data.get("ParameterApplyStatus") is not None:
        out["parameter_apply_status"] = data["ParameterApplyStatus"]
    if data.get("NodeIdsToReboot") is not None:
        import capo_dax.types.node_identifier_list

        out["node_ids_to_reboot"] = (
            capo_dax.types.node_identifier_list._deserialize_aws_json_1_1(
                data["NodeIdsToReboot"]
            )
        )
    return out
