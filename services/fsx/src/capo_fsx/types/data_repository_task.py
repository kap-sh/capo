"""Generated from Smithy shape ``com.amazonaws.fsx#DataRepositoryTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.capacity_to_release
    import capo_fsx.types.completion_report
    import capo_fsx.types.creation_time
    import capo_fsx.types.data_repository_task_failure_details
    import capo_fsx.types.data_repository_task_lifecycle
    import capo_fsx.types.data_repository_task_paths
    import capo_fsx.types.data_repository_task_status
    import capo_fsx.types.data_repository_task_type
    import capo_fsx.types.end_time
    import capo_fsx.types.file_cache_id
    import capo_fsx.types.file_system_id
    import capo_fsx.types.release_configuration
    import capo_fsx.types.resource_arn
    import capo_fsx.types.start_time
    import capo_fsx.types.tags
    import capo_fsx.types.task_id


class DataRepositoryTask(TypedDict, closed=True):
    task_id: NotRequired["capo_fsx.types.task_id.TaskId"]
    """<p>The system-generated, unique 17-digit ID of the data repository task.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.data_repository_task_lifecycle.DataRepositoryTaskLifecycle"
    ]
    """<p>The lifecycle status of the data repository task, as follows:</p> <ul> <li> <p> <code>PENDING</code> - The task has not started.</p> </li> <li> <p> <code>EXECUTING</code> - The task is in process.</p> </li> <li> <p> <code>FAILED</code> - The task was not able to be completed. For example, there may be files the task failed to process. The <a>DataRepositoryTaskFailureDetails</a> property provides more information about task failures.</p> </li> <li> <p> <code>SUCCEEDED</code> - The task has completed successfully.</p> </li> <li> <p> <code>CANCELED</code> - The task was canceled and it did not complete.</p> </li> <li> <p> <code>CANCELING</code> - The task is in process of being canceled.</p> </li> </ul> <note> <p>You cannot delete an FSx for Lustre file system if there are data repository tasks for the file system in the <code>PENDING</code> or <code>EXECUTING</code> states. Please retry when the data repository task is finished (with a status of <code>CANCELED</code>, <code>SUCCEEDED</code>, or <code>FAILED</code>). You can use the DescribeDataRepositoryTask action to monitor the task status. Contact the FSx team if you need to delete your file system immediately.</p> </note>"""
    type: NotRequired["capo_fsx.types.data_repository_task_type.DataRepositoryTaskType"]
    """<p>The type of data repository task.</p> <ul> <li> <p> <code>EXPORT_TO_REPOSITORY</code> tasks export from your Amazon FSx for Lustre file system to a linked data repository.</p> </li> <li> <p> <code>IMPORT_METADATA_FROM_REPOSITORY</code> tasks import metadata changes from a linked S3 bucket to your Amazon FSx for Lustre file system.</p> </li> <li> <p> <code>RELEASE_DATA_FROM_FILESYSTEM</code> tasks release files in your Amazon FSx for Lustre file system that have been exported to a linked S3 bucket and that meet your specified release criteria.</p> </li> <li> <p> <code>AUTO_RELEASE_DATA</code> tasks automatically release files from an Amazon File Cache resource.</p> </li> </ul>"""
    creation_time: NotRequired["capo_fsx.types.creation_time.CreationTime"]
    start_time: NotRequired["capo_fsx.types.start_time.StartTime"]
    """<p>The time the system began processing the task.</p>"""
    end_time: NotRequired["capo_fsx.types.end_time.EndTime"]
    """<p>The time the system completed processing the task, populated after the task is complete.</p>"""
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    tags: NotRequired["capo_fsx.types.tags.Tags"]
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The globally unique ID of the file system.</p>"""
    paths: NotRequired[
        "capo_fsx.types.data_repository_task_paths.DataRepositoryTaskPaths"
    ]
    """<p>An array of paths that specify the data for the data repository task to process. For example, in an EXPORT_TO_REPOSITORY task, the paths specify which data to export to the linked data repository.</p> <p>(Default) If <code>Paths</code> is not specified, Amazon FSx uses the file system root directory.</p>"""
    failure_details: NotRequired[
        "capo_fsx.types.data_repository_task_failure_details.DataRepositoryTaskFailureDetails"
    ]
    """<p>Failure message describing why the task failed, it is populated only when <code>Lifecycle</code> is set to <code>FAILED</code>.</p>"""
    status: NotRequired[
        "capo_fsx.types.data_repository_task_status.DataRepositoryTaskStatus"
    ]
    """<p>Provides the status of the number of files that the task has processed successfully and failed to process.</p>"""
    report: NotRequired["capo_fsx.types.completion_report.CompletionReport"]
    capacity_to_release: NotRequired[
        "capo_fsx.types.capacity_to_release.CapacityToRelease"
    ]
    """<p>Specifies the amount of data to release, in GiB, by an Amazon File Cache AUTO_RELEASE_DATA task that automatically releases files from the cache.</p>"""
    file_cache_id: NotRequired["capo_fsx.types.file_cache_id.FileCacheId"]
    """<p>The system-generated, unique ID of the cache.</p>"""
    release_configuration: NotRequired[
        "capo_fsx.types.release_configuration.ReleaseConfiguration"
    ]
    """<p>The configuration that specifies the last accessed time criteria for files that will be released from an Amazon FSx for Lustre file system.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataRepositoryTask:
    out: DataRepositoryTask = {}  # type: ignore[typeddict-item]
    if data.get("TaskId") is not None:
        out["task_id"] = data["TaskId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.data_repository_task_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.data_repository_task_lifecycle._deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("Type") is not None:
        import capo_fsx.types.data_repository_task_type

        out["type"] = (
            capo_fsx.types.data_repository_task_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_fsx.types.creation_time

        out["creation_time"] = capo_fsx.types.creation_time._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("StartTime") is not None:
        import capo_fsx.types.start_time

        out["start_time"] = capo_fsx.types.start_time._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_fsx.types.end_time

        out["end_time"] = capo_fsx.types.end_time._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags._deserialize_aws_json_1_1(data["Tags"])
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("Paths") is not None:
        import capo_fsx.types.data_repository_task_paths

        out["paths"] = (
            capo_fsx.types.data_repository_task_paths._deserialize_aws_json_1_1(
                data["Paths"]
            )
        )
    if data.get("FailureDetails") is not None:
        import capo_fsx.types.data_repository_task_failure_details

        out["failure_details"] = (
            capo_fsx.types.data_repository_task_failure_details._deserialize_aws_json_1_1(
                data["FailureDetails"]
            )
        )
    if data.get("Status") is not None:
        import capo_fsx.types.data_repository_task_status

        out["status"] = (
            capo_fsx.types.data_repository_task_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Report") is not None:
        import capo_fsx.types.completion_report

        out["report"] = capo_fsx.types.completion_report._deserialize_aws_json_1_1(
            data["Report"]
        )
    if data.get("CapacityToRelease") is not None:
        out["capacity_to_release"] = data["CapacityToRelease"]
    if data.get("FileCacheId") is not None:
        out["file_cache_id"] = data["FileCacheId"]
    if data.get("ReleaseConfiguration") is not None:
        import capo_fsx.types.release_configuration

        out["release_configuration"] = (
            capo_fsx.types.release_configuration._deserialize_aws_json_1_1(
                data["ReleaseConfiguration"]
            )
        )
    return out
