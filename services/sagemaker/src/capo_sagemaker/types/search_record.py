"""Generated from Smithy shape ``com.amazonaws.sagemaker#SearchRecord``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint
    import capo_sagemaker.types.experiment
    import capo_sagemaker.types.feature_group
    import capo_sagemaker.types.feature_metadata
    import capo_sagemaker.types.hub_content
    import capo_sagemaker.types.hyper_parameter_tuning_job_search_entity
    import capo_sagemaker.types.job
    import capo_sagemaker.types.model_card
    import capo_sagemaker.types.model_dashboard_model
    import capo_sagemaker.types.model_package
    import capo_sagemaker.types.model_package_group
    import capo_sagemaker.types.pipeline
    import capo_sagemaker.types.pipeline_execution
    import capo_sagemaker.types.pipeline_version
    import capo_sagemaker.types.project
    import capo_sagemaker.types.training_job
    import capo_sagemaker.types.trial
    import capo_sagemaker.types.trial_component


class SearchRecord(TypedDict, closed=True):
    training_job: NotRequired["capo_sagemaker.types.training_job.TrainingJob"]
    """<p>The properties of a training job.</p>"""
    experiment: NotRequired["capo_sagemaker.types.experiment.Experiment"]
    """<p>The properties of an experiment.</p>"""
    trial: NotRequired["capo_sagemaker.types.trial.Trial"]
    """<p>The properties of a trial.</p>"""
    trial_component: NotRequired["capo_sagemaker.types.trial_component.TrialComponent"]
    """<p>The properties of a trial component.</p>"""
    endpoint: NotRequired["capo_sagemaker.types.endpoint.Endpoint"]
    model_package: NotRequired["capo_sagemaker.types.model_package.ModelPackage"]
    model_package_group: NotRequired[
        "capo_sagemaker.types.model_package_group.ModelPackageGroup"
    ]
    pipeline: NotRequired["capo_sagemaker.types.pipeline.Pipeline"]
    pipeline_execution: NotRequired[
        "capo_sagemaker.types.pipeline_execution.PipelineExecution"
    ]
    pipeline_version: NotRequired[
        "capo_sagemaker.types.pipeline_version.PipelineVersion"
    ]
    """<p>The version of the pipeline.</p>"""
    feature_group: NotRequired["capo_sagemaker.types.feature_group.FeatureGroup"]
    feature_metadata: NotRequired[
        "capo_sagemaker.types.feature_metadata.FeatureMetadata"
    ]
    """<p>The feature metadata used to search through the features.</p>"""
    project: NotRequired["capo_sagemaker.types.project.Project"]
    """<p>The properties of a project.</p>"""
    hyper_parameter_tuning_job: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_search_entity.HyperParameterTuningJobSearchEntity"
    ]
    """<p>The properties of a hyperparameter tuning job.</p>"""
    model_card: NotRequired["capo_sagemaker.types.model_card.ModelCard"]
    """<p>An Amazon SageMaker Model Card that documents details about a machine learning model.</p>"""
    model: NotRequired["capo_sagemaker.types.model_dashboard_model.ModelDashboardModel"]
    job: NotRequired["capo_sagemaker.types.job.Job"]
    """<p>The properties of a job.</p>"""
    hub_content: NotRequired["capo_sagemaker.types.hub_content.HubContent"]
    """<p>The properties of a hub content resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchRecord:
    out: SearchRecord = {}  # type: ignore[typeddict-item]
    if data.get("TrainingJob") is not None:
        import capo_sagemaker.types.training_job

        out["training_job"] = (
            capo_sagemaker.types.training_job._deserialize_aws_json_1_1(
                data["TrainingJob"]
            )
        )
    if data.get("Experiment") is not None:
        import capo_sagemaker.types.experiment

        out["experiment"] = capo_sagemaker.types.experiment._deserialize_aws_json_1_1(
            data["Experiment"]
        )
    if data.get("Trial") is not None:
        import capo_sagemaker.types.trial

        out["trial"] = capo_sagemaker.types.trial._deserialize_aws_json_1_1(
            data["Trial"]
        )
    if data.get("TrialComponent") is not None:
        import capo_sagemaker.types.trial_component

        out["trial_component"] = (
            capo_sagemaker.types.trial_component._deserialize_aws_json_1_1(
                data["TrialComponent"]
            )
        )
    if data.get("Endpoint") is not None:
        import capo_sagemaker.types.endpoint

        out["endpoint"] = capo_sagemaker.types.endpoint._deserialize_aws_json_1_1(
            data["Endpoint"]
        )
    if data.get("ModelPackage") is not None:
        import capo_sagemaker.types.model_package

        out["model_package"] = (
            capo_sagemaker.types.model_package._deserialize_aws_json_1_1(
                data["ModelPackage"]
            )
        )
    if data.get("ModelPackageGroup") is not None:
        import capo_sagemaker.types.model_package_group

        out["model_package_group"] = (
            capo_sagemaker.types.model_package_group._deserialize_aws_json_1_1(
                data["ModelPackageGroup"]
            )
        )
    if data.get("Pipeline") is not None:
        import capo_sagemaker.types.pipeline

        out["pipeline"] = capo_sagemaker.types.pipeline._deserialize_aws_json_1_1(
            data["Pipeline"]
        )
    if data.get("PipelineExecution") is not None:
        import capo_sagemaker.types.pipeline_execution

        out["pipeline_execution"] = (
            capo_sagemaker.types.pipeline_execution._deserialize_aws_json_1_1(
                data["PipelineExecution"]
            )
        )
    if data.get("PipelineVersion") is not None:
        import capo_sagemaker.types.pipeline_version

        out["pipeline_version"] = (
            capo_sagemaker.types.pipeline_version._deserialize_aws_json_1_1(
                data["PipelineVersion"]
            )
        )
    if data.get("FeatureGroup") is not None:
        import capo_sagemaker.types.feature_group

        out["feature_group"] = (
            capo_sagemaker.types.feature_group._deserialize_aws_json_1_1(
                data["FeatureGroup"]
            )
        )
    if data.get("FeatureMetadata") is not None:
        import capo_sagemaker.types.feature_metadata

        out["feature_metadata"] = (
            capo_sagemaker.types.feature_metadata._deserialize_aws_json_1_1(
                data["FeatureMetadata"]
            )
        )
    if data.get("Project") is not None:
        import capo_sagemaker.types.project

        out["project"] = capo_sagemaker.types.project._deserialize_aws_json_1_1(
            data["Project"]
        )
    if data.get("HyperParameterTuningJob") is not None:
        import capo_sagemaker.types.hyper_parameter_tuning_job_search_entity

        out["hyper_parameter_tuning_job"] = (
            capo_sagemaker.types.hyper_parameter_tuning_job_search_entity._deserialize_aws_json_1_1(
                data["HyperParameterTuningJob"]
            )
        )
    if data.get("ModelCard") is not None:
        import capo_sagemaker.types.model_card

        out["model_card"] = capo_sagemaker.types.model_card._deserialize_aws_json_1_1(
            data["ModelCard"]
        )
    if data.get("Model") is not None:
        import capo_sagemaker.types.model_dashboard_model

        out["model"] = (
            capo_sagemaker.types.model_dashboard_model._deserialize_aws_json_1_1(
                data["Model"]
            )
        )
    if data.get("Job") is not None:
        import capo_sagemaker.types.job

        out["job"] = capo_sagemaker.types.job._deserialize_aws_json_1_1(data["Job"])
    if data.get("HubContent") is not None:
        import capo_sagemaker.types.hub_content

        out["hub_content"] = capo_sagemaker.types.hub_content._deserialize_aws_json_1_1(
            data["HubContent"]
        )
    return out


def _redact_sensitive(value: SearchRecord) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "model_package" in value:
        import capo_sagemaker.types.model_package

        out["model_package"] = capo_sagemaker.types.model_package._redact_sensitive(
            value["model_package"]
        )
    if "model_card" in value:
        import capo_sagemaker.types.model_card

        out["model_card"] = capo_sagemaker.types.model_card._redact_sensitive(
            value["model_card"]
        )
    return out
