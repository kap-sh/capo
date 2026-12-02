"""Generated from Smithy shape ``com.amazonaws.pcs#UpdateClusterSlurmConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.cgroup_custom_settings
    import capo_pcs.types.job_submit_plugin_list
    import capo_pcs.types.slurm_custom_settings
    import capo_pcs.types.slurmdbd_custom_settings
    import capo_pcs.types.update_accounting_request
    import capo_pcs.types.update_slurm_rest_request


class UpdateClusterSlurmConfigurationRequest(TypedDict, closed=True):
    scale_down_idle_time_in_seconds: NotRequired["int"]
    """<p>The time (in seconds) before an idle node is scaled down.</p> <p>Default: <code>600</code> </p>"""
    slurm_custom_settings: NotRequired[
        "capo_pcs.types.slurm_custom_settings.SlurmCustomSettings"
    ]
    """<p>Additional Slurm-specific configuration that directly maps to Slurm settings.</p>"""
    slurmdbd_custom_settings: NotRequired[
        "capo_pcs.types.slurmdbd_custom_settings.SlurmdbdCustomSettings"
    ]
    """<p>Additional SlurmDBD-specific configuration that directly maps to SlurmDBD settings.</p>"""
    cgroup_custom_settings: NotRequired[
        "capo_pcs.types.cgroup_custom_settings.CgroupCustomSettings"
    ]
    """<p>Additional Cgroup-specific configuration that directly maps to Cgroup settings.</p>"""
    job_submit_plugins: NotRequired[
        "capo_pcs.types.job_submit_plugin_list.JobSubmitPluginList"
    ]
    """<p>The job submit plugins to run on the cluster controller. Use job submit plugins to execute custom scripts during job submission and job modification to validate or modify the job's configuration. Custom scripts can accept or reject jobs based on their configuration or modify the configuration before job execution.</p>"""
    accounting: NotRequired[
        "capo_pcs.types.update_accounting_request.UpdateAccountingRequest"
    ]
    """<p>The accounting configuration includes configurable settings for Slurm accounting.</p>"""
    slurm_rest: NotRequired[
        "capo_pcs.types.update_slurm_rest_request.UpdateSlurmRestRequest"
    ]
    """<p>The Slurm REST API configuration for the cluster.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdateClusterSlurmConfigurationRequest) -> dict:
    out: dict = {}
    if "scale_down_idle_time_in_seconds" in value:
        out["scaleDownIdleTimeInSeconds"] = value["scale_down_idle_time_in_seconds"]
    if "slurm_custom_settings" in value:
        import capo_pcs.types.slurm_custom_settings

        out["slurmCustomSettings"] = (
            capo_pcs.types.slurm_custom_settings.serialize_aws_json_1_0(
                value["slurm_custom_settings"]
            )
        )
    if "slurmdbd_custom_settings" in value:
        import capo_pcs.types.slurmdbd_custom_settings

        out["slurmdbdCustomSettings"] = (
            capo_pcs.types.slurmdbd_custom_settings.serialize_aws_json_1_0(
                value["slurmdbd_custom_settings"]
            )
        )
    if "cgroup_custom_settings" in value:
        import capo_pcs.types.cgroup_custom_settings

        out["cgroupCustomSettings"] = (
            capo_pcs.types.cgroup_custom_settings.serialize_aws_json_1_0(
                value["cgroup_custom_settings"]
            )
        )
    if "job_submit_plugins" in value:
        import capo_pcs.types.job_submit_plugin_list

        out["jobSubmitPlugins"] = (
            capo_pcs.types.job_submit_plugin_list.serialize_aws_json_1_0(
                value["job_submit_plugins"]
            )
        )
    if "accounting" in value:
        import capo_pcs.types.update_accounting_request

        out["accounting"] = (
            capo_pcs.types.update_accounting_request.serialize_aws_json_1_0(
                value["accounting"]
            )
        )
    if "slurm_rest" in value:
        import capo_pcs.types.update_slurm_rest_request

        out["slurmRest"] = (
            capo_pcs.types.update_slurm_rest_request.serialize_aws_json_1_0(
                value["slurm_rest"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> UpdateClusterSlurmConfigurationRequest:
    out: UpdateClusterSlurmConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("scaleDownIdleTimeInSeconds") is not None:
        out["scale_down_idle_time_in_seconds"] = data["scaleDownIdleTimeInSeconds"]
    if data.get("slurmCustomSettings") is not None:
        import capo_pcs.types.slurm_custom_settings

        out["slurm_custom_settings"] = (
            capo_pcs.types.slurm_custom_settings.deserialize_aws_json_1_0(
                data["slurmCustomSettings"]
            )
        )
    if data.get("slurmdbdCustomSettings") is not None:
        import capo_pcs.types.slurmdbd_custom_settings

        out["slurmdbd_custom_settings"] = (
            capo_pcs.types.slurmdbd_custom_settings.deserialize_aws_json_1_0(
                data["slurmdbdCustomSettings"]
            )
        )
    if data.get("cgroupCustomSettings") is not None:
        import capo_pcs.types.cgroup_custom_settings

        out["cgroup_custom_settings"] = (
            capo_pcs.types.cgroup_custom_settings.deserialize_aws_json_1_0(
                data["cgroupCustomSettings"]
            )
        )
    if data.get("jobSubmitPlugins") is not None:
        import capo_pcs.types.job_submit_plugin_list

        out["job_submit_plugins"] = (
            capo_pcs.types.job_submit_plugin_list.deserialize_aws_json_1_0(
                data["jobSubmitPlugins"]
            )
        )
    if data.get("accounting") is not None:
        import capo_pcs.types.update_accounting_request

        out["accounting"] = (
            capo_pcs.types.update_accounting_request.deserialize_aws_json_1_0(
                data["accounting"]
            )
        )
    if data.get("slurmRest") is not None:
        import capo_pcs.types.update_slurm_rest_request

        out["slurm_rest"] = (
            capo_pcs.types.update_slurm_rest_request.deserialize_aws_json_1_0(
                data["slurmRest"]
            )
        )
    return out
