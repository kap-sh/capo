"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetDeploymentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.alias_summary_list
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.deployment_arn
    import capo_amplifygen3.types.deployment_backend
    import capo_amplifygen3.types.deployment_branch
    import capo_amplifygen3.types.deployment_id
    import capo_amplifygen3.types.deployment_source_config
    import capo_amplifygen3.types.deployment_status
    import capo_amplifygen3.types.deployment_status_reason_code
    import capo_amplifygen3.types.deployment_steps
    import capo_amplifygen3.types.description
    import capo_amplifygen3.types.domain_name
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_variable_output_list
    import capo_amplifygen3.types.session_policy
    import capo_amplifygen3.types.status_reason


class GetDeploymentResponse(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId"
    """<p>The ID of the deployment.</p>"""
    deployment_arn: "capo_amplifygen3.types.deployment_arn.DeploymentArn"
    """<p>The Amazon Resource Name (ARN) of the deployment.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.deployment_source_config.DeploymentSourceConfig"
    ]
    """<p>The source configuration for the deployment.</p>"""
    description: NotRequired["capo_amplifygen3.types.description.Description"]
    """<p>The description of the deployment.</p>"""
    status: "capo_amplifygen3.types.deployment_status.DeploymentStatus"
    """<p>The status of the deployment.</p>"""
    domain_name: NotRequired["capo_amplifygen3.types.domain_name.DomainName"]
    """<p>The fully qualified domain name.</p>"""
    aliases: NotRequired["capo_amplifygen3.types.alias_summary_list.AliasSummaryList"]
    """<p>The aliases.</p>"""
    environment_variables: NotRequired[
        "capo_amplifygen3.types.environment_variable_output_list.EnvironmentVariableOutputList"
    ]
    """<p>The environment variables.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the deployment was created. The value is in ISO-8601 format.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The time at which processing started. The value is in ISO-8601 format.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The time at which processing ended. The value is in ISO-8601 format.</p>"""
    expired_at: NotRequired["datetime.datetime"]
    """<p>The time at which the deployment expired. The value is in ISO-8601 format.</p>"""
    status_reason: NotRequired["capo_amplifygen3.types.status_reason.StatusReason"]
    """<p>The reason for the status.</p>"""
    status_reason_code: NotRequired[
        "capo_amplifygen3.types.deployment_status_reason_code.DeploymentStatusReasonCode"
    ]
    """<p>A code that identifies the reason for the status.</p>"""
    session_policy: NotRequired["capo_amplifygen3.types.session_policy.SessionPolicy"]
    """<p>The IAM session policy, as a JSON document, that the app's runtime was scoped to for this deployment.</p>"""
    branch: NotRequired["capo_amplifygen3.types.deployment_branch.DeploymentBranch"]
    """<p>The branch that the deployment ran against. Present after the deployment's branch exists.</p>"""
    backend: NotRequired["capo_amplifygen3.types.deployment_backend.DeploymentBackend"]
    """<p>The backend settings that the deployment captured when it was created. Present only when the app has a backend.</p>"""
    steps: NotRequired["capo_amplifygen3.types.deployment_steps.DeploymentSteps"]
    """<p>The steps of the deployment. Each step that applies to the deployment is present from the time that the deployment is created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeploymentResponse) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["DeploymentId"] = value["deployment_id"]
    out["DeploymentArn"] = value["deployment_arn"]
    out["EnvironmentName"] = value["environment_name"]
    if "source_config" in value:
        import capo_amplifygen3.types.deployment_source_config

        out["SourceConfig"] = (
            capo_amplifygen3.types.deployment_source_config.serialize_json(
                value["source_config"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    import capo_amplifygen3.types.deployment_status

    out["Status"] = capo_amplifygen3.types.deployment_status.serialize_json(
        value["status"]
    )
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "aliases" in value:
        import capo_amplifygen3.types.alias_summary_list

        out["Aliases"] = capo_amplifygen3.types.alias_summary_list.serialize_json(
            value["aliases"]
        )
    if "environment_variables" in value:
        import capo_amplifygen3.types.environment_variable_output_list

        out["EnvironmentVariables"] = (
            capo_amplifygen3.types.environment_variable_output_list.serialize_json(
                value["environment_variables"]
            )
        )
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "started_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["StartedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["started_at"]
        )
    if "ended_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["EndedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["ended_at"]
        )
    if "expired_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["ExpiredAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["expired_at"]
        )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    if "status_reason_code" in value:
        import capo_amplifygen3.types.deployment_status_reason_code

        out["StatusReasonCode"] = (
            capo_amplifygen3.types.deployment_status_reason_code.serialize_json(
                value["status_reason_code"]
            )
        )
    if "session_policy" in value:
        out["SessionPolicy"] = value["session_policy"]
    if "branch" in value:
        import capo_amplifygen3.types.deployment_branch

        out["Branch"] = capo_amplifygen3.types.deployment_branch.serialize_json(
            value["branch"]
        )
    if "backend" in value:
        import capo_amplifygen3.types.deployment_backend

        out["Backend"] = capo_amplifygen3.types.deployment_backend.serialize_json(
            value["backend"]
        )
    if "steps" in value:
        import capo_amplifygen3.types.deployment_steps

        out["Steps"] = capo_amplifygen3.types.deployment_steps.serialize_json(
            value["steps"]
        )
    return out


def deserialize_json(data: dict) -> GetDeploymentResponse:
    out: GetDeploymentResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    else:
        out["deployment_id"] = ""
    if data.get("DeploymentArn") is not None:
        out["deployment_arn"] = data["DeploymentArn"]
    else:
        out["deployment_arn"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.deployment_source_config

        out["source_config"] = (
            capo_amplifygen3.types.deployment_source_config.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.deployment_status

        out["status"] = capo_amplifygen3.types.deployment_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.deployment_status.DeploymentStatus", ""
        )
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("Aliases") is not None:
        import capo_amplifygen3.types.alias_summary_list

        out["aliases"] = capo_amplifygen3.types.alias_summary_list.deserialize_json(
            data["Aliases"]
        )
    if data.get("EnvironmentVariables") is not None:
        import capo_amplifygen3.types.environment_variable_output_list

        out["environment_variables"] = (
            capo_amplifygen3.types.environment_variable_output_list.deserialize_json(
                data["EnvironmentVariables"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("StartedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["started_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["ended_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["EndedAt"]
        )
    if data.get("ExpiredAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["expired_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["ExpiredAt"]
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("StatusReasonCode") is not None:
        import capo_amplifygen3.types.deployment_status_reason_code

        out["status_reason_code"] = (
            capo_amplifygen3.types.deployment_status_reason_code.deserialize_json(
                data["StatusReasonCode"]
            )
        )
    if data.get("SessionPolicy") is not None:
        out["session_policy"] = data["SessionPolicy"]
    if data.get("Branch") is not None:
        import capo_amplifygen3.types.deployment_branch

        out["branch"] = capo_amplifygen3.types.deployment_branch.deserialize_json(
            data["Branch"]
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.deployment_backend

        out["backend"] = capo_amplifygen3.types.deployment_backend.deserialize_json(
            data["Backend"]
        )
    if data.get("Steps") is not None:
        import capo_amplifygen3.types.deployment_steps

        out["steps"] = capo_amplifygen3.types.deployment_steps.deserialize_json(
            data["Steps"]
        )
    return out


def redact_sensitive(value: GetDeploymentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        import capo_amplifygen3.types.environment_variable_output_list

        out["environment_variables"] = (
            capo_amplifygen3.types.environment_variable_output_list.redact_sensitive(
                value["environment_variables"]
            )
        )
    return out
