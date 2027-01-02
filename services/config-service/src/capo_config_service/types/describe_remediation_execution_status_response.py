"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeRemediationExecutionStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.remediation_execution_statuses
    import capo_config_service.types.string


class DescribeRemediationExecutionStatusResponse(TypedDict, closed=True):
    remediation_execution_statuses: NotRequired[
        "capo_config_service.types.remediation_execution_statuses.RemediationExecutionStatuses"
    ]
    """<p>Returns a list of remediation execution statuses objects.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeRemediationExecutionStatusResponse:
    out: DescribeRemediationExecutionStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("RemediationExecutionStatuses") is not None:
        import capo_config_service.types.remediation_execution_statuses

        out["remediation_execution_statuses"] = (
            capo_config_service.types.remediation_execution_statuses._deserialize_aws_json_1_1(
                data["RemediationExecutionStatuses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
