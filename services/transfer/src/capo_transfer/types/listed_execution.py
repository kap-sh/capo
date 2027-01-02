"""Generated from Smithy shape ``com.amazonaws.transfer#ListedExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.execution_id
    import capo_transfer.types.execution_status
    import capo_transfer.types.file_location
    import capo_transfer.types.service_metadata


class ListedExecution(TypedDict, closed=True):
    execution_id: NotRequired["capo_transfer.types.execution_id.ExecutionId"]
    """<p>A unique identifier for the execution of a workflow.</p>"""
    initial_file_location: NotRequired["capo_transfer.types.file_location.FileLocation"]
    """<p>A structure that describes the Amazon S3 or EFS file location. This is the file location when the execution begins: if the file is being copied, this is the initial (as opposed to destination) file location.</p>"""
    service_metadata: NotRequired[
        "capo_transfer.types.service_metadata.ServiceMetadata"
    ]
    """<p>A container object for the session details that are associated with a workflow.</p>"""
    status: NotRequired["capo_transfer.types.execution_status.ExecutionStatus"]
    """<p>The status is one of the execution. Can be in progress, completed, exception encountered, or handling the exception.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListedExecution:
    out: ListedExecution = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionId") is not None:
        out["execution_id"] = data["ExecutionId"]
    if data.get("InitialFileLocation") is not None:
        import capo_transfer.types.file_location

        out["initial_file_location"] = (
            capo_transfer.types.file_location._deserialize_aws_json_1_1(
                data["InitialFileLocation"]
            )
        )
    if data.get("ServiceMetadata") is not None:
        import capo_transfer.types.service_metadata

        out["service_metadata"] = (
            capo_transfer.types.service_metadata._deserialize_aws_json_1_1(
                data["ServiceMetadata"]
            )
        )
    if data.get("Status") is not None:
        import capo_transfer.types.execution_status

        out["status"] = capo_transfer.types.execution_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out
