"""Generated from Smithy shape ``com.amazonaws.pcs#ComputeNodeGroupSlurmConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.gres_custom_settings
    import capo_pcs.types.slurm_custom_settings


class ComputeNodeGroupSlurmConfiguration(TypedDict, closed=True):
    scale_down_idle_time_in_seconds: NotRequired["int"]
    """<p>The time (in seconds) before an idle node is scaled down. If not specified, the cluster-level setting applies. This overrides the cluster-level <code>scaleDownIdleTimeInSeconds</code> setting. A value of <code>-1</code> removes the override and applies the cluster-level setting to this compute node group. Requires Slurm version 25.11 or later.</p>"""
    slurm_custom_settings: NotRequired[
        "capo_pcs.types.slurm_custom_settings.SlurmCustomSettings"
    ]
    """<p>Additional Slurm-specific configuration that directly maps to Slurm settings.</p>"""
    gres_custom_settings: NotRequired[
        "capo_pcs.types.gres_custom_settings.GresCustomSettings"
    ]
    """<p>The additional Slurm <code>gres.conf</code> records for the compute node group. Each item is a map of <code>gres.conf</code> attribute names to values that describes one <code>gres.conf</code> record, such as a GPU topology, MIG, MPS, or custom GRES entry. PCS adds the <code>NodeName=</code> prefix and merges these records with the GPU record it derives from the instance type.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ComputeNodeGroupSlurmConfiguration:
    out: ComputeNodeGroupSlurmConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("scaleDownIdleTimeInSeconds") is not None:
        out["scale_down_idle_time_in_seconds"] = data["scaleDownIdleTimeInSeconds"]
    if data.get("slurmCustomSettings") is not None:
        import capo_pcs.types.slurm_custom_settings

        out["slurm_custom_settings"] = (
            capo_pcs.types.slurm_custom_settings._deserialize_aws_json_1_0(
                data["slurmCustomSettings"]
            )
        )
    if data.get("gresCustomSettings") is not None:
        import capo_pcs.types.gres_custom_settings

        out["gres_custom_settings"] = (
            capo_pcs.types.gres_custom_settings._deserialize_aws_json_1_0(
                data["gresCustomSettings"]
            )
        )
    return out
