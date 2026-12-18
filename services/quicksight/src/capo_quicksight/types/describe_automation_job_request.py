"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAutomationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.automate_id
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.boolean


class DescribeAutomationJobRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the automation job.</p>"""
    automation_group_id: "capo_quicksight.types.automate_id.AutomateId"
    """<p>The ID of the automation group that contains the automation.</p>"""
    automation_id: "capo_quicksight.types.automate_id.AutomateId"
    """<p>The ID of the automation that the job belongs to.</p>"""
    include_input_payload: NotRequired["capo_quicksight.types.boolean.Boolean"]
    """<p>A Boolean value that indicates whether to include the input payload in the response. If set to <code>true</code>, the input payload will be included. If set to <code>false</code>, the input payload will be returned as <code>null</code>.</p>"""
    include_output_payload: NotRequired["capo_quicksight.types.boolean.Boolean"]
    """<p>A Boolean value that indicates whether to include the output payload in the response. If set to <code>true</code>, the output payload will be included. If set to <code>false</code>, the output payload will be returned as <code>null</code>.</p>"""
    job_id: "capo_quicksight.types.automate_id.AutomateId"
    """<p>The ID of the automation job to describe.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAutomationJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAutomationJobRequest:
    out: DescribeAutomationJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("AutomationGroupId") is not None:
        out["automation_group_id"] = data["AutomationGroupId"]
    else:
        out["automation_group_id"] = ""
    if data.get("AutomationId") is not None:
        out["automation_id"] = data["AutomationId"]
    else:
        out["automation_id"] = ""
    if data.get("IncludeInputPayload") is not None:
        out["include_input_payload"] = data["IncludeInputPayload"]
    if data.get("IncludeOutputPayload") is not None:
        out["include_output_payload"] = data["IncludeOutputPayload"]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    return out
