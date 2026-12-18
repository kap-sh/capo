"""Generated from Smithy shape ``com.amazonaws.iot#DeleteJobExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.execution_number
    import capo_iot.types.force_flag
    import capo_iot.types.job_id
    import capo_iot.types.namespace_id
    import capo_iot.types.thing_name


class DeleteJobExecutionRequest(TypedDict, closed=True):
    job_id: "capo_iot.types.job_id.JobId"
    """<p>The ID of the job whose execution on a particular device will be deleted.</p>"""
    thing_name: "capo_iot.types.thing_name.ThingName"
    """<p>The name of the thing whose job execution will be deleted.</p>"""
    execution_number: "capo_iot.types.execution_number.ExecutionNumber"
    """<p>The ID of the job execution to be deleted. The <code>executionNumber</code> refers to the execution of a particular job on a particular device.</p> <p>Note that once a job execution is deleted, the <code>executionNumber</code> may be reused by IoT, so be sure you get and use the correct value here.</p>"""
    force: NotRequired["capo_iot.types.force_flag.ForceFlag"]
    """<p>(Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can only delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED" or "CANCELED") or an exception will occur. The default is false.</p> <note> <p>Deleting a job execution which is "IN_PROGRESS", will cause the device to be unable to access job information or update the job execution status. Use caution and ensure that the device is able to recover to a valid state.</p> </note>"""
    namespace_id: NotRequired["capo_iot.types.namespace_id.NamespaceId"]
    """<p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.</p> <p> <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note> <p>The <code>namespaceId</code> feature is only supported by IoT Greengrass at this time. For more information, see <a href="https://docs.aws.amazon.com/greengrass/v2/developerguide/setting-up.html">Setting up IoT Greengrass core devices.</a> </p> </note>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteJobExecutionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteJobExecutionRequest:
    out: DeleteJobExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    else:
        out["thing_name"] = ""
    if data.get("executionNumber") is not None:
        out["execution_number"] = data["executionNumber"]
    else:
        out["execution_number"] = 0
    if data.get("force") is not None:
        out["force"] = data["force"]
    if data.get("namespaceId") is not None:
        out["namespace_id"] = data["namespaceId"]
    return out
