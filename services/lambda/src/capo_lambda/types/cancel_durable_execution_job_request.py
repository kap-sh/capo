"""Generated from Smithy shape ``com.amazonaws.lambda#CancelDurableExecutionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job_id
    import capo_lambda.types.namespaced_function_name


class CancelDurableExecutionJobRequest(TypedDict, closed=True):
    function_name: "capo_lambda.types.namespaced_function_name.NamespacedFunctionName"
    """<p>The name or ARN of the Lambda durable function. You can specify the function in one of the following formats:</p> <ul> <li> <p>Function name, such as <code>my-function</code> or <code>my-function:1</code> with a version.</p> </li> <li> <p>Function ARN, such as <code>arn:aws:lambda:us-west-2:123456789012:function:my-function</code>.</p> </li> <li> <p>Partial ARN, such as <code>123456789012:function:my-function</code>.</p> </li> </ul> <p>You can append a version number or <code>$LATEST</code> to any of the formats. For a function that uses Lambda Managed Instances, you can also append <code>$LATEST.PUBLISHED</code>. You can't specify an alias. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.</p> <p>You don't need to specify a version. If you do, and the job wasn't started for that version or covers all versions, this operation returns a <code>ResourceNotFoundException</code>.</p>"""
    job_id: "capo_lambda.types.durable_execution_job_id.DurableExecutionJobId"
    """<p>The ID of the job. <code>StopDurableExecutionsByFunction</code> returns this ID when it starts the job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelDurableExecutionJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelDurableExecutionJobRequest:
    out: CancelDurableExecutionJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("FunctionName") is not None:
        out["function_name"] = data["FunctionName"]
    else:
        out["function_name"] = ""
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    return out
