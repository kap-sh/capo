"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#StartDeploymentConfigurationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_marketplace_deployment.types.deployment_configuration_detail
    import capo_marketplace_deployment.types.deployment_configuration_job_id
    import capo_marketplace_deployment.types.deployment_configuration_job_status


class StartDeploymentConfigurationJobResponse(TypedDict, closed=True):
    job_id: "capo_marketplace_deployment.types.deployment_configuration_job_id.DeploymentConfigurationJobId"
    """<p>The unique identifier of the deployment configuration job.</p>"""
    configuration: "capo_marketplace_deployment.types.deployment_configuration_detail.DeploymentConfigurationDetail"
    """<p>The deployment configuration submitted with the job.</p>"""
    status: "capo_marketplace_deployment.types.deployment_configuration_job_status.DeploymentConfigurationJobStatus"
    """<p>The status of the deployment configuration job. The value is <code>IN_PROGRESS</code>.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the job was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartDeploymentConfigurationJobResponse) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    import capo_marketplace_deployment.types.deployment_configuration_detail

    out["configuration"] = (
        capo_marketplace_deployment.types.deployment_configuration_detail.serialize_json(
            value["configuration"]
        )
    )
    import capo_marketplace_deployment.types.deployment_configuration_job_status

    out["status"] = (
        capo_marketplace_deployment.types.deployment_configuration_job_status.serialize_json(
            value["status"]
        )
    )
    import capo_marketplace_deployment._protocol.serialize

    out["createdAt"] = capo_marketplace_deployment._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    return out


def deserialize_json(data: dict) -> StartDeploymentConfigurationJobResponse:
    out: StartDeploymentConfigurationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    if data.get("configuration") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_detail

        out["configuration"] = (
            capo_marketplace_deployment.types.deployment_configuration_detail.deserialize_json(
                data["configuration"]
            )
        )
    else:
        out["configuration"] = {"$unknown": {"name": ""}}
    if data.get("status") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_job_status

        out["status"] = (
            capo_marketplace_deployment.types.deployment_configuration_job_status.deserialize_json(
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
    return out
