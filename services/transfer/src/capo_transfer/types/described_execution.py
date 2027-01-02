"""Generated from Smithy shape ``com.amazonaws.transfer#DescribedExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.execution_id
    import capo_transfer.types.execution_results
    import capo_transfer.types.execution_status
    import capo_transfer.types.file_location
    import capo_transfer.types.logging_configuration
    import capo_transfer.types.posix_profile
    import capo_transfer.types.role
    import capo_transfer.types.service_metadata


class DescribedExecution(TypedDict, closed=True):
    execution_id: NotRequired["capo_transfer.types.execution_id.ExecutionId"]
    """<p>A unique identifier for the execution of a workflow.</p>"""
    initial_file_location: NotRequired["capo_transfer.types.file_location.FileLocation"]
    """<p>A structure that describes the Amazon S3 or EFS file location. This is the file location when the execution begins: if the file is being copied, this is the initial (as opposed to destination) file location.</p>"""
    service_metadata: NotRequired[
        "capo_transfer.types.service_metadata.ServiceMetadata"
    ]
    """<p>A container object for the session details that are associated with a workflow.</p>"""
    execution_role: NotRequired["capo_transfer.types.role.Role"]
    """<p>The IAM role associated with the execution.</p>"""
    logging_configuration: NotRequired[
        "capo_transfer.types.logging_configuration.LoggingConfiguration"
    ]
    """<p>The IAM logging role associated with the execution.</p>"""
    posix_profile: NotRequired["capo_transfer.types.posix_profile.PosixProfile"]
    status: NotRequired["capo_transfer.types.execution_status.ExecutionStatus"]
    """<p>The status is one of the execution. Can be in progress, completed, exception encountered, or handling the exception. </p>"""
    results: NotRequired["capo_transfer.types.execution_results.ExecutionResults"]
    """<p>A structure that describes the execution results. This includes a list of the steps along with the details of each step, error type and message (if any), and the <code>OnExceptionSteps</code> structure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribedExecution:
    out: DescribedExecution = {}  # type: ignore[typeddict-item]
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
    if data.get("ExecutionRole") is not None:
        out["execution_role"] = data["ExecutionRole"]
    if data.get("LoggingConfiguration") is not None:
        import capo_transfer.types.logging_configuration

        out["logging_configuration"] = (
            capo_transfer.types.logging_configuration._deserialize_aws_json_1_1(
                data["LoggingConfiguration"]
            )
        )
    if data.get("PosixProfile") is not None:
        import capo_transfer.types.posix_profile

        out["posix_profile"] = (
            capo_transfer.types.posix_profile._deserialize_aws_json_1_1(
                data["PosixProfile"]
            )
        )
    if data.get("Status") is not None:
        import capo_transfer.types.execution_status

        out["status"] = capo_transfer.types.execution_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Results") is not None:
        import capo_transfer.types.execution_results

        out["results"] = (
            capo_transfer.types.execution_results._deserialize_aws_json_1_1(
                data["Results"]
            )
        )
    return out
