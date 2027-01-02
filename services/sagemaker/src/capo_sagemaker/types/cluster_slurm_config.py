"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterSlurmConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_partition_names
    import capo_sagemaker.types.cluster_slurm_node_type


class ClusterSlurmConfig(TypedDict, closed=True):
    node_type: "capo_sagemaker.types.cluster_slurm_node_type.ClusterSlurmNodeType"
    """<p>The type of Slurm node for the instance group. Valid values are <code>Controller</code>, <code>Worker</code>, and <code>Login</code>.</p>"""
    partition_names: NotRequired[
        "capo_sagemaker.types.cluster_partition_names.ClusterPartitionNames"
    ]
    """<p>The list of Slurm partition names that the instance group belongs to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterSlurmConfig) -> dict:
    out: dict = {}
    import capo_sagemaker.types.cluster_slurm_node_type

    out["NodeType"] = (
        capo_sagemaker.types.cluster_slurm_node_type._serialize_aws_json_1_1(
            value["node_type"]
        )
    )
    if "partition_names" in value:
        import capo_sagemaker.types.cluster_partition_names

        out["PartitionNames"] = (
            capo_sagemaker.types.cluster_partition_names._serialize_aws_json_1_1(
                value["partition_names"]
            )
        )
    return out
