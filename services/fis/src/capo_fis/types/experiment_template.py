"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.creation_time
    import capo_fis.types.experiment_template_action_map
    import capo_fis.types.experiment_template_description
    import capo_fis.types.experiment_template_experiment_options
    import capo_fis.types.experiment_template_id
    import capo_fis.types.experiment_template_log_configuration
    import capo_fis.types.experiment_template_report_configuration
    import capo_fis.types.experiment_template_stop_condition_list
    import capo_fis.types.experiment_template_target_map
    import capo_fis.types.last_update_time
    import capo_fis.types.resource_arn
    import capo_fis.types.role_arn
    import capo_fis.types.tag_map
    import capo_fis.types.target_account_configurations_count


class ExperimentTemplate(TypedDict, closed=True):
    id: NotRequired["capo_fis.types.experiment_template_id.ExperimentTemplateId"]
    """<p>The ID of the experiment template.</p>"""
    arn: NotRequired["capo_fis.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the experiment template.</p>"""
    description: NotRequired[
        "capo_fis.types.experiment_template_description.ExperimentTemplateDescription"
    ]
    """<p>The description for the experiment template.</p>"""
    targets: NotRequired[
        "capo_fis.types.experiment_template_target_map.ExperimentTemplateTargetMap"
    ]
    """<p>The targets for the experiment.</p>"""
    actions: NotRequired[
        "capo_fis.types.experiment_template_action_map.ExperimentTemplateActionMap"
    ]
    """<p>The actions for the experiment.</p>"""
    stop_conditions: NotRequired[
        "capo_fis.types.experiment_template_stop_condition_list.ExperimentTemplateStopConditionList"
    ]
    """<p>The stop conditions for the experiment.</p>"""
    creation_time: NotRequired["capo_fis.types.creation_time.CreationTime"]
    """<p>The time the experiment template was created.</p>"""
    last_update_time: NotRequired["capo_fis.types.last_update_time.LastUpdateTime"]
    """<p>The time the experiment template was last updated.</p>"""
    role_arn: NotRequired["capo_fis.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role.</p>"""
    tags: NotRequired["capo_fis.types.tag_map.TagMap"]
    """<p>The tags for the experiment template.</p>"""
    log_configuration: NotRequired[
        "capo_fis.types.experiment_template_log_configuration.ExperimentTemplateLogConfiguration"
    ]
    """<p>The configuration for experiment logging.</p>"""
    experiment_options: NotRequired[
        "capo_fis.types.experiment_template_experiment_options.ExperimentTemplateExperimentOptions"
    ]
    """<p>The experiment options for an experiment template.</p>"""
    target_account_configurations_count: NotRequired[
        "capo_fis.types.target_account_configurations_count.TargetAccountConfigurationsCount"
    ]
    """<p>The count of target account configurations for the experiment template.</p>"""
    experiment_report_configuration: NotRequired[
        "capo_fis.types.experiment_template_report_configuration.ExperimentTemplateReportConfiguration"
    ]
    """<p>Describes the report configuration for the experiment template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplate:
    out: ExperimentTemplate = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("targets") is not None:
        import capo_fis.types.experiment_template_target_map

        out["targets"] = (
            capo_fis.types.experiment_template_target_map._deserialize_json(
                data["targets"]
            )
        )
    if data.get("actions") is not None:
        import capo_fis.types.experiment_template_action_map

        out["actions"] = (
            capo_fis.types.experiment_template_action_map._deserialize_json(
                data["actions"]
            )
        )
    if data.get("stopConditions") is not None:
        import capo_fis.types.experiment_template_stop_condition_list

        out["stop_conditions"] = (
            capo_fis.types.experiment_template_stop_condition_list._deserialize_json(
                data["stopConditions"]
            )
        )
    if data.get("creationTime") is not None:
        import capo_fis.types.creation_time

        out["creation_time"] = capo_fis.types.creation_time._deserialize_json(
            data["creationTime"]
        )
    if data.get("lastUpdateTime") is not None:
        import capo_fis.types.last_update_time

        out["last_update_time"] = capo_fis.types.last_update_time._deserialize_json(
            data["lastUpdateTime"]
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("tags") is not None:
        import capo_fis.types.tag_map

        out["tags"] = capo_fis.types.tag_map._deserialize_json(data["tags"])
    if data.get("logConfiguration") is not None:
        import capo_fis.types.experiment_template_log_configuration

        out["log_configuration"] = (
            capo_fis.types.experiment_template_log_configuration._deserialize_json(
                data["logConfiguration"]
            )
        )
    if data.get("experimentOptions") is not None:
        import capo_fis.types.experiment_template_experiment_options

        out["experiment_options"] = (
            capo_fis.types.experiment_template_experiment_options._deserialize_json(
                data["experimentOptions"]
            )
        )
    if data.get("targetAccountConfigurationsCount") is not None:
        out["target_account_configurations_count"] = data[
            "targetAccountConfigurationsCount"
        ]
    if data.get("experimentReportConfiguration") is not None:
        import capo_fis.types.experiment_template_report_configuration

        out["experiment_report_configuration"] = (
            capo_fis.types.experiment_template_report_configuration._deserialize_json(
                data["experimentReportConfiguration"]
            )
        )
    return out
