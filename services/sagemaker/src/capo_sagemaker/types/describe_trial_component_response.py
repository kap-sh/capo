"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeTrialComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.experiment_entity_name
    import capo_sagemaker.types.lineage_group_arn
    import capo_sagemaker.types.metadata_properties
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.trial_component_arn
    import capo_sagemaker.types.trial_component_artifacts
    import capo_sagemaker.types.trial_component_metric_summaries
    import capo_sagemaker.types.trial_component_parameters
    import capo_sagemaker.types.trial_component_source
    import capo_sagemaker.types.trial_component_sources
    import capo_sagemaker.types.trial_component_status
    import capo_sagemaker.types.user_context


class DescribeTrialComponentResponse(TypedDict, closed=True):
    trial_component_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the trial component.</p>"""
    trial_component_arn: NotRequired[
        "capo_sagemaker.types.trial_component_arn.TrialComponentArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the trial component.</p>"""
    display_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the component as displayed. If <code>DisplayName</code> isn't specified, <code>TrialComponentName</code> is displayed.</p>"""
    source: NotRequired[
        "capo_sagemaker.types.trial_component_source.TrialComponentSource"
    ]
    """<p>The Amazon Resource Name (ARN) of the source and, optionally, the job type.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.trial_component_status.TrialComponentStatus"
    ]
    """<p>The status of the component. States include:</p> <ul> <li> <p>InProgress</p> </li> <li> <p>Completed</p> </li> <li> <p>Failed</p> </li> </ul>"""
    start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the component started.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the component ended.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the component was created.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    """<p>Who created the trial component.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the component was last modified.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    """<p>Who last modified the component.</p>"""
    parameters: NotRequired[
        "capo_sagemaker.types.trial_component_parameters.TrialComponentParameters"
    ]
    """<p>The hyperparameters of the component.</p>"""
    input_artifacts: NotRequired[
        "capo_sagemaker.types.trial_component_artifacts.TrialComponentArtifacts"
    ]
    """<p>The input artifacts of the component.</p>"""
    output_artifacts: NotRequired[
        "capo_sagemaker.types.trial_component_artifacts.TrialComponentArtifacts"
    ]
    """<p>The output artifacts of the component.</p>"""
    metadata_properties: NotRequired[
        "capo_sagemaker.types.metadata_properties.MetadataProperties"
    ]
    metrics: NotRequired[
        "capo_sagemaker.types.trial_component_metric_summaries.TrialComponentMetricSummaries"
    ]
    """<p>The metrics for the component.</p>"""
    lineage_group_arn: NotRequired[
        "capo_sagemaker.types.lineage_group_arn.LineageGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the lineage group.</p>"""
    sources: NotRequired[
        "capo_sagemaker.types.trial_component_sources.TrialComponentSources"
    ]
    """<p>A list of ARNs and, if applicable, job types for multiple sources of an experiment run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTrialComponentResponse:
    out: DescribeTrialComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrialComponentName") is not None:
        out["trial_component_name"] = data["TrialComponentName"]
    if data.get("TrialComponentArn") is not None:
        out["trial_component_arn"] = data["TrialComponentArn"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("Source") is not None:
        import capo_sagemaker.types.trial_component_source

        out["source"] = (
            capo_sagemaker.types.trial_component_source._deserialize_aws_json_1_1(
                data["Source"]
            )
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.trial_component_status

        out["status"] = (
            capo_sagemaker.types.trial_component_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    if data.get("Parameters") is not None:
        import capo_sagemaker.types.trial_component_parameters

        out["parameters"] = (
            capo_sagemaker.types.trial_component_parameters._deserialize_aws_json_1_1(
                data["Parameters"]
            )
        )
    if data.get("InputArtifacts") is not None:
        import capo_sagemaker.types.trial_component_artifacts

        out["input_artifacts"] = (
            capo_sagemaker.types.trial_component_artifacts._deserialize_aws_json_1_1(
                data["InputArtifacts"]
            )
        )
    if data.get("OutputArtifacts") is not None:
        import capo_sagemaker.types.trial_component_artifacts

        out["output_artifacts"] = (
            capo_sagemaker.types.trial_component_artifacts._deserialize_aws_json_1_1(
                data["OutputArtifacts"]
            )
        )
    if data.get("MetadataProperties") is not None:
        import capo_sagemaker.types.metadata_properties

        out["metadata_properties"] = (
            capo_sagemaker.types.metadata_properties._deserialize_aws_json_1_1(
                data["MetadataProperties"]
            )
        )
    if data.get("Metrics") is not None:
        import capo_sagemaker.types.trial_component_metric_summaries

        out["metrics"] = (
            capo_sagemaker.types.trial_component_metric_summaries._deserialize_aws_json_1_1(
                data["Metrics"]
            )
        )
    if data.get("LineageGroupArn") is not None:
        out["lineage_group_arn"] = data["LineageGroupArn"]
    if data.get("Sources") is not None:
        import capo_sagemaker.types.trial_component_sources

        out["sources"] = (
            capo_sagemaker.types.trial_component_sources._deserialize_aws_json_1_1(
                data["Sources"]
            )
        )
    return out
