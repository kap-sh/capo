"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_securityagent.types.cloud_watch_log
    import capo_securityagent.types.code_remediation_strategy
    import capo_securityagent.types.document_list
    import capo_securityagent.types.error_information
    import capo_securityagent.types.execution_context_list
    import capo_securityagent.types.integrated_repository_list
    import capo_securityagent.types.job_status
    import capo_securityagent.types.report_destination
    import capo_securityagent.types.service_role
    import capo_securityagent.types.source_code_repository_list
    import capo_securityagent.types.step_list


class CodeReviewJob(TypedDict, closed=True):
    code_review_job_id: NotRequired["str"]
    """<p>The unique identifier of the code review job.</p>"""
    code_review_id: NotRequired["str"]
    """<p>The unique identifier of the code review associated with the job.</p>"""
    title: NotRequired["str"]
    """<p>The title of the code review job.</p>"""
    overview: NotRequired["str"]
    """<p>An overview of the code review job results.</p>"""
    status: NotRequired["capo_securityagent.types.job_status.JobStatus"]
    """<p>The current status of the code review job.</p>"""
    documents: NotRequired["capo_securityagent.types.document_list.DocumentList"]
    """<p>The list of documents providing context for the code review job.</p>"""
    source_code: NotRequired[
        "capo_securityagent.types.source_code_repository_list.SourceCodeRepositoryList"
    ]
    """<p>The list of source code repositories analyzed during the code review job.</p>"""
    steps: NotRequired["capo_securityagent.types.step_list.StepList"]
    """<p>The list of steps in the code review job execution.</p>"""
    execution_context: NotRequired[
        "capo_securityagent.types.execution_context_list.ExecutionContextList"
    ]
    """<p>The execution context messages for the code review job.</p>"""
    service_role: NotRequired["capo_securityagent.types.service_role.ServiceRole"]
    """<p>The IAM service role used for the code review job.</p>"""
    log_config: NotRequired["capo_securityagent.types.cloud_watch_log.CloudWatchLog"]
    """<p>The CloudWatch Logs configuration for the code review job.</p>"""
    error_information: NotRequired[
        "capo_securityagent.types.error_information.ErrorInformation"
    ]
    """<p>Error information if the code review job encountered an error.</p>"""
    integrated_repositories: NotRequired[
        "capo_securityagent.types.integrated_repository_list.IntegratedRepositoryList"
    ]
    """<p>The list of integrated repositories associated with the code review job.</p>"""
    code_remediation_strategy: NotRequired[
        "capo_securityagent.types.code_remediation_strategy.CodeRemediationStrategy"
    ]
    """<p>The code remediation strategy for the code review job.</p>"""
    max_task_hours: NotRequired["float"]
    """<p>The maximum number of billable task hours allowed for this code review job. If the cumulative task hours reach this limit, the job is gracefully stopped.</p>"""
    report_destination: NotRequired[
        "capo_securityagent.types.report_destination.ReportDestination"
    ]
    """<p>The destination for publishing scan reports to an integrated document provider.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time the code review job was created, in UTC format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time the code review job was last updated, in UTC format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeReviewJob:
    out: CodeReviewJob = {}  # type: ignore[typeddict-item]
    if data.get("codeReviewJobId") is not None:
        out["code_review_job_id"] = data["codeReviewJobId"]
    if data.get("codeReviewId") is not None:
        out["code_review_id"] = data["codeReviewId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("overview") is not None:
        out["overview"] = data["overview"]
    if data.get("status") is not None:
        import capo_securityagent.types.job_status

        out["status"] = capo_securityagent.types.job_status._deserialize_json(
            data["status"]
        )
    if data.get("documents") is not None:
        import capo_securityagent.types.document_list

        out["documents"] = capo_securityagent.types.document_list._deserialize_json(
            data["documents"]
        )
    if data.get("sourceCode") is not None:
        import capo_securityagent.types.source_code_repository_list

        out["source_code"] = (
            capo_securityagent.types.source_code_repository_list._deserialize_json(
                data["sourceCode"]
            )
        )
    if data.get("steps") is not None:
        import capo_securityagent.types.step_list

        out["steps"] = capo_securityagent.types.step_list._deserialize_json(
            data["steps"]
        )
    if data.get("executionContext") is not None:
        import capo_securityagent.types.execution_context_list

        out["execution_context"] = (
            capo_securityagent.types.execution_context_list._deserialize_json(
                data["executionContext"]
            )
        )
    if data.get("serviceRole") is not None:
        out["service_role"] = data["serviceRole"]
    if data.get("logConfig") is not None:
        import capo_securityagent.types.cloud_watch_log

        out["log_config"] = capo_securityagent.types.cloud_watch_log._deserialize_json(
            data["logConfig"]
        )
    if data.get("errorInformation") is not None:
        import capo_securityagent.types.error_information

        out["error_information"] = (
            capo_securityagent.types.error_information._deserialize_json(
                data["errorInformation"]
            )
        )
    if data.get("integratedRepositories") is not None:
        import capo_securityagent.types.integrated_repository_list

        out["integrated_repositories"] = (
            capo_securityagent.types.integrated_repository_list._deserialize_json(
                data["integratedRepositories"]
            )
        )
    if data.get("codeRemediationStrategy") is not None:
        import capo_securityagent.types.code_remediation_strategy

        out["code_remediation_strategy"] = (
            capo_securityagent.types.code_remediation_strategy._deserialize_json(
                data["codeRemediationStrategy"]
            )
        )
    if data.get("maxTaskHours") is not None:
        out["max_task_hours"] = float(data["maxTaskHours"])
    if data.get("reportDestination") is not None:
        import capo_securityagent.types.report_destination

        out["report_destination"] = (
            capo_securityagent.types.report_destination._deserialize_json(
                data["reportDestination"]
            )
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    return out
