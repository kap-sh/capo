"""Generated from Smithy shape ``com.amazonaws.fis#Experiment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.creation_time
    import capo_fis.types.experiment_action_map
    import capo_fis.types.experiment_end_time
    import capo_fis.types.experiment_id
    import capo_fis.types.experiment_log_configuration
    import capo_fis.types.experiment_options
    import capo_fis.types.experiment_report
    import capo_fis.types.experiment_report_configuration
    import capo_fis.types.experiment_start_time
    import capo_fis.types.experiment_state
    import capo_fis.types.experiment_stop_condition_list
    import capo_fis.types.experiment_target_map
    import capo_fis.types.experiment_template_id
    import capo_fis.types.resource_arn
    import capo_fis.types.role_arn
    import capo_fis.types.tag_map
    import capo_fis.types.target_account_configurations_count


class Experiment(TypedDict, closed=True):
    id: NotRequired["capo_fis.types.experiment_id.ExperimentId"]
    """<p>The ID of the experiment.</p>"""
    arn: NotRequired["capo_fis.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the experiment.</p>"""
    experiment_template_id: NotRequired[
        "capo_fis.types.experiment_template_id.ExperimentTemplateId"
    ]
    """<p>The ID of the experiment template.</p>"""
    role_arn: NotRequired["capo_fis.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role that grants the FIS service permission to perform service actions on your behalf.</p>"""
    state: NotRequired["capo_fis.types.experiment_state.ExperimentState"]
    """<p>The state of the experiment.</p>"""
    targets: NotRequired["capo_fis.types.experiment_target_map.ExperimentTargetMap"]
    """<p>The targets for the experiment.</p>"""
    actions: NotRequired["capo_fis.types.experiment_action_map.ExperimentActionMap"]
    """<p>The actions for the experiment.</p>"""
    stop_conditions: NotRequired[
        "capo_fis.types.experiment_stop_condition_list.ExperimentStopConditionList"
    ]
    """<p>The stop conditions for the experiment.</p>"""
    creation_time: NotRequired["capo_fis.types.creation_time.CreationTime"]
    """<p>The time that the experiment was created.</p>"""
    start_time: NotRequired["capo_fis.types.experiment_start_time.ExperimentStartTime"]
    """<p>The time that the experiment started.</p>"""
    end_time: NotRequired["capo_fis.types.experiment_end_time.ExperimentEndTime"]
    """<p>The time that the experiment ended.</p>"""
    tags: NotRequired["capo_fis.types.tag_map.TagMap"]
    """<p>The tags for the experiment.</p>"""
    log_configuration: NotRequired[
        "capo_fis.types.experiment_log_configuration.ExperimentLogConfiguration"
    ]
    """<p>The configuration for experiment logging.</p>"""
    experiment_options: NotRequired[
        "capo_fis.types.experiment_options.ExperimentOptions"
    ]
    """<p>The experiment options for the experiment.</p>"""
    target_account_configurations_count: NotRequired[
        "capo_fis.types.target_account_configurations_count.TargetAccountConfigurationsCount"
    ]
    """<p>The count of target account configurations for the experiment.</p>"""
    experiment_report_configuration: NotRequired[
        "capo_fis.types.experiment_report_configuration.ExperimentReportConfiguration"
    ]
    """<p>The experiment report configuration for the experiment.</p>"""
    experiment_report: NotRequired["capo_fis.types.experiment_report.ExperimentReport"]
    """<p>The experiment report for the experiment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Experiment:
    out: Experiment = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("experimentTemplateId") is not None:
        out["experiment_template_id"] = data["experimentTemplateId"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("state") is not None:
        import capo_fis.types.experiment_state

        out["state"] = capo_fis.types.experiment_state._deserialize_json(data["state"])
    if data.get("targets") is not None:
        import capo_fis.types.experiment_target_map

        out["targets"] = capo_fis.types.experiment_target_map._deserialize_json(
            data["targets"]
        )
    if data.get("actions") is not None:
        import capo_fis.types.experiment_action_map

        out["actions"] = capo_fis.types.experiment_action_map._deserialize_json(
            data["actions"]
        )
    if data.get("stopConditions") is not None:
        import capo_fis.types.experiment_stop_condition_list

        out["stop_conditions"] = (
            capo_fis.types.experiment_stop_condition_list._deserialize_json(
                data["stopConditions"]
            )
        )
    if data.get("creationTime") is not None:
        import capo_fis.types.creation_time

        out["creation_time"] = capo_fis.types.creation_time._deserialize_json(
            data["creationTime"]
        )
    if data.get("startTime") is not None:
        import capo_fis.types.experiment_start_time

        out["start_time"] = capo_fis.types.experiment_start_time._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_fis.types.experiment_end_time

        out["end_time"] = capo_fis.types.experiment_end_time._deserialize_json(
            data["endTime"]
        )
    if data.get("tags") is not None:
        import capo_fis.types.tag_map

        out["tags"] = capo_fis.types.tag_map._deserialize_json(data["tags"])
    if data.get("logConfiguration") is not None:
        import capo_fis.types.experiment_log_configuration

        out["log_configuration"] = (
            capo_fis.types.experiment_log_configuration._deserialize_json(
                data["logConfiguration"]
            )
        )
    if data.get("experimentOptions") is not None:
        import capo_fis.types.experiment_options

        out["experiment_options"] = capo_fis.types.experiment_options._deserialize_json(
            data["experimentOptions"]
        )
    if data.get("targetAccountConfigurationsCount") is not None:
        out["target_account_configurations_count"] = data[
            "targetAccountConfigurationsCount"
        ]
    if data.get("experimentReportConfiguration") is not None:
        import capo_fis.types.experiment_report_configuration

        out["experiment_report_configuration"] = (
            capo_fis.types.experiment_report_configuration._deserialize_json(
                data["experimentReportConfiguration"]
            )
        )
    if data.get("experimentReport") is not None:
        import capo_fis.types.experiment_report

        out["experiment_report"] = capo_fis.types.experiment_report._deserialize_json(
            data["experimentReport"]
        )
    return out
