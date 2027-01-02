"""Generated from Smithy shape ``com.amazonaws.emrserverless#StartJobRunRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.application_id
    import capo_emr_serverless.types.client_token
    import capo_emr_serverless.types.configuration_overrides
    import capo_emr_serverless.types.duration
    import capo_emr_serverless.types.flex_execution
    import capo_emr_serverless.types.iam_role_arn
    import capo_emr_serverless.types.job_driver
    import capo_emr_serverless.types.job_run_execution_iam_policy
    import capo_emr_serverless.types.job_run_mode
    import capo_emr_serverless.types.retry_policy
    import capo_emr_serverless.types.string256
    import capo_emr_serverless.types.tag_map


class StartJobRunRequest(TypedDict, closed=True):
    application_id: "capo_emr_serverless.types.application_id.ApplicationId"
    """<p>The ID of the application on which to run the job.</p>"""
    client_token: "capo_emr_serverless.types.client_token.ClientToken"
    """<p>The client idempotency token of the job run to start. Its value must be unique for each request.</p>"""
    execution_role_arn: "capo_emr_serverless.types.iam_role_arn.IAMRoleArn"
    """<p>The execution role ARN for the job run.</p>"""
    execution_iam_policy: NotRequired[
        "capo_emr_serverless.types.job_run_execution_iam_policy.JobRunExecutionIamPolicy"
    ]
    """<p>You can pass an optional IAM policy. The resulting job IAM role permissions will be an intersection of this policy and the policy associated with your job execution role.</p>"""
    job_driver: NotRequired["capo_emr_serverless.types.job_driver.JobDriver"]
    """<p>The job driver for the job run.</p>"""
    configuration_overrides: NotRequired[
        "capo_emr_serverless.types.configuration_overrides.ConfigurationOverrides"
    ]
    """<p>The configuration overrides for the job run.</p>"""
    tags: NotRequired["capo_emr_serverless.types.tag_map.TagMap"]
    """<p>The tags assigned to the job run.</p>"""
    execution_timeout_minutes: NotRequired[
        "capo_emr_serverless.types.duration.Duration"
    ]
    """<p>The maximum duration, in minutes, for the job run. If the job run exceeds this duration, Amazon EMR Serverless cancels it automatically.</p> <p>For BATCH mode job runs, the maximum value is 10080 minutes (7 days) starting with Amazon EMR release 7.11. Setting a value of 0 to disable the timeout is no longer supported for BATCH mode job runs.</p>"""
    name: NotRequired["capo_emr_serverless.types.string256.String256"]
    """<p>The optional job run name. This doesn't have to be unique.</p>"""
    mode: NotRequired["capo_emr_serverless.types.job_run_mode.JobRunMode"]
    """<p>The mode of the job run when it starts.</p>"""
    retry_policy: NotRequired["capo_emr_serverless.types.retry_policy.RetryPolicy"]
    """<p>The retry policy when job run starts.</p>"""
    flex_execution: NotRequired[
        "capo_emr_serverless.types.flex_execution.FlexExecution"
    ]
    """<p>The Amazon EMR Serverless Flex settings for the job run. If you don't specify these settings, the job run doesn't use Flex capacity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartJobRunRequest) -> dict:
    out: dict = {}
    out["clientToken"] = value["client_token"]
    out["executionRoleArn"] = value["execution_role_arn"]
    if "execution_iam_policy" in value:
        import capo_emr_serverless.types.job_run_execution_iam_policy

        out["executionIamPolicy"] = (
            capo_emr_serverless.types.job_run_execution_iam_policy._serialize_json(
                value["execution_iam_policy"]
            )
        )
    if "job_driver" in value:
        import capo_emr_serverless.types.job_driver

        out["jobDriver"] = capo_emr_serverless.types.job_driver._serialize_json(
            value["job_driver"]
        )
    if "configuration_overrides" in value:
        import capo_emr_serverless.types.configuration_overrides

        out["configurationOverrides"] = (
            capo_emr_serverless.types.configuration_overrides._serialize_json(
                value["configuration_overrides"]
            )
        )
    if "tags" in value:
        import capo_emr_serverless.types.tag_map

        out["tags"] = capo_emr_serverless.types.tag_map._serialize_json(value["tags"])
    if "execution_timeout_minutes" in value:
        out["executionTimeoutMinutes"] = value["execution_timeout_minutes"]
    if "name" in value:
        out["name"] = value["name"]
    if "mode" in value:
        out["mode"] = value["mode"]
    if "retry_policy" in value:
        import capo_emr_serverless.types.retry_policy

        out["retryPolicy"] = capo_emr_serverless.types.retry_policy._serialize_json(
            value["retry_policy"]
        )
    if "flex_execution" in value:
        import capo_emr_serverless.types.flex_execution

        out["flexExecution"] = capo_emr_serverless.types.flex_execution._serialize_json(
            value["flex_execution"]
        )
    return out


def _redact_sensitive(value: StartJobRunRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job_driver" in value:
        import capo_emr_serverless.types.job_driver

        out["job_driver"] = capo_emr_serverless.types.job_driver._redact_sensitive(
            value["job_driver"]
        )
    if "configuration_overrides" in value:
        import capo_emr_serverless.types.configuration_overrides

        out["configuration_overrides"] = (
            capo_emr_serverless.types.configuration_overrides._redact_sensitive(
                value["configuration_overrides"]
            )
        )
    return out
