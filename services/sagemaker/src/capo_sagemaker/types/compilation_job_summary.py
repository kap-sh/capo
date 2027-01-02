"""Generated from Smithy shape ``com.amazonaws.sagemaker#CompilationJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.compilation_job_arn
    import capo_sagemaker.types.compilation_job_status
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.target_device
    import capo_sagemaker.types.target_platform_accelerator
    import capo_sagemaker.types.target_platform_arch
    import capo_sagemaker.types.target_platform_os
    import capo_sagemaker.types.timestamp


class CompilationJobSummary(TypedDict, closed=True):
    compilation_job_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the model compilation job that you want a summary for.</p>"""
    compilation_job_arn: NotRequired[
        "capo_sagemaker.types.compilation_job_arn.CompilationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model compilation job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The time when the model compilation job was created.</p>"""
    compilation_start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the model compilation job started.</p>"""
    compilation_end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the model compilation job completed.</p>"""
    compilation_target_device: NotRequired[
        "capo_sagemaker.types.target_device.TargetDevice"
    ]
    """<p>The type of device that the model will run on after the compilation job has completed.</p>"""
    compilation_target_platform_os: NotRequired[
        "capo_sagemaker.types.target_platform_os.TargetPlatformOs"
    ]
    """<p>The type of OS that the model will run on after the compilation job has completed.</p>"""
    compilation_target_platform_arch: NotRequired[
        "capo_sagemaker.types.target_platform_arch.TargetPlatformArch"
    ]
    """<p>The type of architecture that the model will run on after the compilation job has completed.</p>"""
    compilation_target_platform_accelerator: NotRequired[
        "capo_sagemaker.types.target_platform_accelerator.TargetPlatformAccelerator"
    ]
    """<p>The type of accelerator that the model will run on after the compilation job has completed.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The time when the model compilation job was last modified.</p>"""
    compilation_job_status: NotRequired[
        "capo_sagemaker.types.compilation_job_status.CompilationJobStatus"
    ]
    """<p>The status of the model compilation job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CompilationJobSummary:
    out: CompilationJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("CompilationJobName") is not None:
        out["compilation_job_name"] = data["CompilationJobName"]
    if data.get("CompilationJobArn") is not None:
        out["compilation_job_arn"] = data["CompilationJobArn"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("CompilationStartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["compilation_start_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["CompilationStartTime"]
            )
        )
    if data.get("CompilationEndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["compilation_end_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["CompilationEndTime"]
            )
        )
    if data.get("CompilationTargetDevice") is not None:
        import capo_sagemaker.types.target_device

        out["compilation_target_device"] = (
            capo_sagemaker.types.target_device._deserialize_aws_json_1_1(
                data["CompilationTargetDevice"]
            )
        )
    if data.get("CompilationTargetPlatformOs") is not None:
        import capo_sagemaker.types.target_platform_os

        out["compilation_target_platform_os"] = (
            capo_sagemaker.types.target_platform_os._deserialize_aws_json_1_1(
                data["CompilationTargetPlatformOs"]
            )
        )
    if data.get("CompilationTargetPlatformArch") is not None:
        import capo_sagemaker.types.target_platform_arch

        out["compilation_target_platform_arch"] = (
            capo_sagemaker.types.target_platform_arch._deserialize_aws_json_1_1(
                data["CompilationTargetPlatformArch"]
            )
        )
    if data.get("CompilationTargetPlatformAccelerator") is not None:
        import capo_sagemaker.types.target_platform_accelerator

        out["compilation_target_platform_accelerator"] = (
            capo_sagemaker.types.target_platform_accelerator._deserialize_aws_json_1_1(
                data["CompilationTargetPlatformAccelerator"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("CompilationJobStatus") is not None:
        import capo_sagemaker.types.compilation_job_status

        out["compilation_job_status"] = (
            capo_sagemaker.types.compilation_job_status._deserialize_aws_json_1_1(
                data["CompilationJobStatus"]
            )
        )
    return out
