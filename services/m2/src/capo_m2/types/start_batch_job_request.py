"""Generated from Smithy shape ``com.amazonaws.m2#StartBatchJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.auth_secrets_manager_arn
    import capo_m2.types.batch_job_identifier
    import capo_m2.types.batch_job_parameters_map
    import capo_m2.types.identifier


class StartBatchJobRequest(TypedDict, closed=True):
    application_id: "capo_m2.types.identifier.Identifier"
    """<p>The unique identifier of the application associated with this batch job.</p>"""
    batch_job_identifier: "capo_m2.types.batch_job_identifier.BatchJobIdentifier"
    """<p>The unique identifier of the batch job.</p>"""
    job_params: NotRequired[
        "capo_m2.types.batch_job_parameters_map.BatchJobParametersMap"
    ]
    """<p>The collection of batch job parameters. For details about limits for keys and values, see <a href="https://www.ibm.com/docs/en/workload-automation/9.3.0?topic=zos-coding-variables-in-jcl">Coding variables in JCL</a>.</p>"""
    auth_secrets_manager_arn: NotRequired[
        "capo_m2.types.auth_secrets_manager_arn.AuthSecretsManagerArn"
    ]
    """<p>The Amazon Web Services Secrets Manager containing user's credentials for authentication and authorization for Start Batch Job execution operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartBatchJobRequest) -> dict:
    out: dict = {}
    import capo_m2.types.batch_job_identifier

    out["batchJobIdentifier"] = capo_m2.types.batch_job_identifier._serialize_json(
        value["batch_job_identifier"]
    )
    if "job_params" in value:
        import capo_m2.types.batch_job_parameters_map

        out["jobParams"] = capo_m2.types.batch_job_parameters_map._serialize_json(
            value["job_params"]
        )
    if "auth_secrets_manager_arn" in value:
        out["authSecretsManagerArn"] = value["auth_secrets_manager_arn"]
    return out
