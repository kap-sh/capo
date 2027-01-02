"""Generated from Smithy shape ``com.amazonaws.eks#NodeRepairConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean
    import capo_eks.types.node_repair_config_overrides_list
    import capo_eks.types.non_zero_integer
    import capo_eks.types.percent_capacity


class NodeRepairConfig(TypedDict, closed=True):
    enabled: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>Specifies whether to enable node auto repair for the node group. Node auto repair is disabled by default.</p>"""
    max_unhealthy_node_threshold_count: NotRequired[
        "capo_eks.types.non_zero_integer.NonZeroInteger"
    ]
    """<p>Specify a count threshold of unhealthy nodes, above which node auto repair actions will stop. When using this, you cannot also set <code>maxUnhealthyNodeThresholdPercentage</code> at the same time.</p>"""
    max_unhealthy_node_threshold_percentage: NotRequired[
        "capo_eks.types.percent_capacity.PercentCapacity"
    ]
    """<p>Specify a percentage threshold of unhealthy nodes, above which node auto repair actions will stop. When using this, you cannot also set <code>maxUnhealthyNodeThresholdCount</code> at the same time.</p>"""
    max_parallel_nodes_repaired_count: NotRequired[
        "capo_eks.types.non_zero_integer.NonZeroInteger"
    ]
    """<p>Specify the maximum number of nodes that can be repaired concurrently or in parallel, expressed as a count of unhealthy nodes. This gives you finer-grained control over the pace of node replacements. When using this, you cannot also set <code>maxParallelNodesRepairedPercentage</code> at the same time.</p>"""
    max_parallel_nodes_repaired_percentage: NotRequired[
        "capo_eks.types.percent_capacity.PercentCapacity"
    ]
    """<p>Specify the maximum number of nodes that can be repaired concurrently or in parallel, expressed as a percentage of unhealthy nodes. This gives you finer-grained control over the pace of node replacements. When using this, you cannot also set <code>maxParallelNodesRepairedCount</code> at the same time.</p>"""
    node_repair_config_overrides: NotRequired[
        "capo_eks.types.node_repair_config_overrides_list.NodeRepairConfigOverridesList"
    ]
    """<p>Specify granular overrides for specific repair actions. These overrides control the repair action and the repair delay time before a node is considered eligible for repair. If you use this, you must specify all the values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NodeRepairConfig) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    if "max_unhealthy_node_threshold_count" in value:
        out["maxUnhealthyNodeThresholdCount"] = value[
            "max_unhealthy_node_threshold_count"
        ]
    if "max_unhealthy_node_threshold_percentage" in value:
        out["maxUnhealthyNodeThresholdPercentage"] = value[
            "max_unhealthy_node_threshold_percentage"
        ]
    if "max_parallel_nodes_repaired_count" in value:
        out["maxParallelNodesRepairedCount"] = value[
            "max_parallel_nodes_repaired_count"
        ]
    if "max_parallel_nodes_repaired_percentage" in value:
        out["maxParallelNodesRepairedPercentage"] = value[
            "max_parallel_nodes_repaired_percentage"
        ]
    if "node_repair_config_overrides" in value:
        import capo_eks.types.node_repair_config_overrides_list

        out["nodeRepairConfigOverrides"] = (
            capo_eks.types.node_repair_config_overrides_list._serialize_json(
                value["node_repair_config_overrides"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NodeRepairConfig:
    out: NodeRepairConfig = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    if data.get("maxUnhealthyNodeThresholdCount") is not None:
        out["max_unhealthy_node_threshold_count"] = data[
            "maxUnhealthyNodeThresholdCount"
        ]
    if data.get("maxUnhealthyNodeThresholdPercentage") is not None:
        out["max_unhealthy_node_threshold_percentage"] = data[
            "maxUnhealthyNodeThresholdPercentage"
        ]
    if data.get("maxParallelNodesRepairedCount") is not None:
        out["max_parallel_nodes_repaired_count"] = data["maxParallelNodesRepairedCount"]
    if data.get("maxParallelNodesRepairedPercentage") is not None:
        out["max_parallel_nodes_repaired_percentage"] = data[
            "maxParallelNodesRepairedPercentage"
        ]
    if data.get("nodeRepairConfigOverrides") is not None:
        import capo_eks.types.node_repair_config_overrides_list

        out["node_repair_config_overrides"] = (
            capo_eks.types.node_repair_config_overrides_list._deserialize_json(
                data["nodeRepairConfigOverrides"]
            )
        )
    return out
