"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#GetDeploymentConfigurationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_marketplace_deployment.types.deployment_configuration_detail
    import capo_marketplace_deployment.types.deployment_configuration_job_error_code
    import capo_marketplace_deployment.types.deployment_configuration_job_id
    import capo_marketplace_deployment.types.deployment_configuration_job_status
    import capo_marketplace_deployment.types.resource_arn


class GetDeploymentConfigurationJobResponse(TypedDict, closed=True):
    job_id: "capo_marketplace_deployment.types.deployment_configuration_job_id.DeploymentConfigurationJobId"
    """<p>The unique identifier of the deployment configuration job.</p>"""
    configuration: "capo_marketplace_deployment.types.deployment_configuration_detail.DeploymentConfigurationDetail"
    """<p>The deployment configuration submitted with the job.</p>"""
    status: "capo_marketplace_deployment.types.deployment_configuration_job_status.DeploymentConfigurationJobStatus"
    """<p>The status of the deployment configuration job.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the job was created.</p>"""
    configuration_arn: NotRequired[
        "capo_marketplace_deployment.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the deployment configuration. This field is present only when the job status is <code>SUCCEEDED</code>.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the job reached the <code>SUCCEEDED</code> or <code>FAILED</code> status.</p>"""
    error_code: NotRequired[
        "capo_marketplace_deployment.types.deployment_configuration_job_error_code.DeploymentConfigurationJobErrorCode"
    ]
    """<p>The error code that describes why the job failed. This field is present only when the job status is <code>FAILED</code>.</p>"""
    message: NotRequired["str"]
    """<p>A message that describes why the job failed. This field is present only when the job status is <code>FAILED</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDeploymentConfigurationJobResponse:
    out: GetDeploymentConfigurationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    if data.get("configuration") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_detail

        out["configuration"] = (
            capo_marketplace_deployment.types.deployment_configuration_detail._deserialize_json(
                data["configuration"]
            )
        )
    else:
        out["configuration"] = {"$unknown": {"name": ""}}
    if data.get("status") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_job_status

        out["status"] = (
            capo_marketplace_deployment.types.deployment_configuration_job_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_marketplace_deployment.types.deployment_configuration_job_status.DeploymentConfigurationJobStatus",
            "",
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("configurationArn") is not None:
        out["configuration_arn"] = data["configurationArn"]
    if data.get("endedAt") is not None:
        import datetime

        out["ended_at"] = datetime.datetime.fromisoformat(
            data["endedAt"].replace("Z", "+00:00")
        )
    if data.get("errorCode") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_job_error_code

        out["error_code"] = (
            capo_marketplace_deployment.types.deployment_configuration_job_error_code._deserialize_json(
                data["errorCode"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
