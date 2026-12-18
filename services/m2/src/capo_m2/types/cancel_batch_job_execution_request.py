"""Generated from Smithy shape ``com.amazonaws.m2#CancelBatchJobExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.auth_secrets_manager_arn
    import capo_m2.types.identifier


class CancelBatchJobExecutionRequest(TypedDict, closed=True):
    application_id: "capo_m2.types.identifier.Identifier"
    """<p>The unique identifier of the application.</p>"""
    execution_id: "capo_m2.types.identifier.Identifier"
    """<p>The unique identifier of the batch job execution.</p>"""
    auth_secrets_manager_arn: NotRequired[
        "capo_m2.types.auth_secrets_manager_arn.AuthSecretsManagerArn"
    ]
    """<p>The Amazon Web Services Secrets Manager containing user's credentials for authentication and authorization for Cancel Batch Job Execution operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelBatchJobExecutionRequest) -> dict:
    out: dict = {}
    if "auth_secrets_manager_arn" in value:
        out["authSecretsManagerArn"] = value["auth_secrets_manager_arn"]
    return out


def deserialize_json(data: dict) -> CancelBatchJobExecutionRequest:
    out: CancelBatchJobExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("executionId") is not None:
        out["execution_id"] = data["executionId"]
    else:
        out["execution_id"] = ""
    if data.get("authSecretsManagerArn") is not None:
        out["auth_secrets_manager_arn"] = data["authSecretsManagerArn"]
    return out
