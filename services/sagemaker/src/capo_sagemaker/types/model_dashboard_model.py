"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelDashboardModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model
    import capo_sagemaker.types.model_dashboard_endpoints
    import capo_sagemaker.types.model_dashboard_model_card
    import capo_sagemaker.types.model_dashboard_monitoring_schedules
    import capo_sagemaker.types.transform_job


class ModelDashboardModel(TypedDict, closed=True):
    model: NotRequired["capo_sagemaker.types.model.Model"]
    """<p>A model displayed in the Model Dashboard.</p>"""
    endpoints: NotRequired[
        "capo_sagemaker.types.model_dashboard_endpoints.ModelDashboardEndpoints"
    ]
    """<p>The endpoints that host a model.</p>"""
    last_batch_transform_job: NotRequired[
        "capo_sagemaker.types.transform_job.TransformJob"
    ]
    monitoring_schedules: NotRequired[
        "capo_sagemaker.types.model_dashboard_monitoring_schedules.ModelDashboardMonitoringSchedules"
    ]
    """<p>The monitoring schedules for a model.</p>"""
    model_card: NotRequired[
        "capo_sagemaker.types.model_dashboard_model_card.ModelDashboardModelCard"
    ]
    """<p>The model card for a model.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelDashboardModel:
    out: ModelDashboardModel = {}  # type: ignore[typeddict-item]
    if data.get("Model") is not None:
        import capo_sagemaker.types.model

        out["model"] = capo_sagemaker.types.model._deserialize_aws_json_1_1(
            data["Model"]
        )
    if data.get("Endpoints") is not None:
        import capo_sagemaker.types.model_dashboard_endpoints

        out["endpoints"] = (
            capo_sagemaker.types.model_dashboard_endpoints._deserialize_aws_json_1_1(
                data["Endpoints"]
            )
        )
    if data.get("LastBatchTransformJob") is not None:
        import capo_sagemaker.types.transform_job

        out["last_batch_transform_job"] = (
            capo_sagemaker.types.transform_job._deserialize_aws_json_1_1(
                data["LastBatchTransformJob"]
            )
        )
    if data.get("MonitoringSchedules") is not None:
        import capo_sagemaker.types.model_dashboard_monitoring_schedules

        out["monitoring_schedules"] = (
            capo_sagemaker.types.model_dashboard_monitoring_schedules._deserialize_aws_json_1_1(
                data["MonitoringSchedules"]
            )
        )
    if data.get("ModelCard") is not None:
        import capo_sagemaker.types.model_dashboard_model_card

        out["model_card"] = (
            capo_sagemaker.types.model_dashboard_model_card._deserialize_aws_json_1_1(
                data["ModelCard"]
            )
        )
    return out
