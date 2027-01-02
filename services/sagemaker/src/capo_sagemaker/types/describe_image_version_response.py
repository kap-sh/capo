"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeImageVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.horovod
    import capo_sagemaker.types.image_arn
    import capo_sagemaker.types.image_base_image
    import capo_sagemaker.types.image_container_image
    import capo_sagemaker.types.image_version_arn
    import capo_sagemaker.types.image_version_number
    import capo_sagemaker.types.image_version_status
    import capo_sagemaker.types.job_type
    import capo_sagemaker.types.ml_framework
    import capo_sagemaker.types.processor
    import capo_sagemaker.types.programming_lang
    import capo_sagemaker.types.release_notes
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.vendor_guidance


class DescribeImageVersionResponse(TypedDict, closed=True):
    base_image: NotRequired["capo_sagemaker.types.image_base_image.ImageBaseImage"]
    """<p>The registry path of the container image on which this image version is based.</p>"""
    container_image: NotRequired[
        "capo_sagemaker.types.image_container_image.ImageContainerImage"
    ]
    """<p>The registry path of the container image that contains this image version.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the version was created.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>When a create or delete operation fails, the reason for the failure.</p>"""
    image_arn: NotRequired["capo_sagemaker.types.image_arn.ImageArn"]
    """<p>The ARN of the image the version is based on.</p>"""
    image_version_arn: NotRequired[
        "capo_sagemaker.types.image_version_arn.ImageVersionArn"
    ]
    """<p>The ARN of the version.</p>"""
    image_version_status: NotRequired[
        "capo_sagemaker.types.image_version_status.ImageVersionStatus"
    ]
    """<p>The status of the version.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the version was last modified.</p>"""
    version: NotRequired["capo_sagemaker.types.image_version_number.ImageVersionNumber"]
    """<p>The version number.</p>"""
    vendor_guidance: NotRequired["capo_sagemaker.types.vendor_guidance.VendorGuidance"]
    """<p>The stability of the image version specified by the maintainer.</p> <ul> <li> <p> <code>NOT_PROVIDED</code>: The maintainers did not provide a status for image version stability.</p> </li> <li> <p> <code>STABLE</code>: The image version is stable.</p> </li> <li> <p> <code>TO_BE_ARCHIVED</code>: The image version is set to be archived. Custom image versions that are set to be archived are automatically archived after three months.</p> </li> <li> <p> <code>ARCHIVED</code>: The image version is archived. Archived image versions are not searchable and are no longer actively supported. </p> </li> </ul>"""
    job_type: NotRequired["capo_sagemaker.types.job_type.JobType"]
    """<p>Indicates SageMaker AI job type compatibility.</p> <ul> <li> <p> <code>TRAINING</code>: The image version is compatible with SageMaker AI training jobs.</p> </li> <li> <p> <code>INFERENCE</code>: The image version is compatible with SageMaker AI inference jobs.</p> </li> <li> <p> <code>NOTEBOOK_KERNEL</code>: The image version is compatible with SageMaker AI notebook kernels.</p> </li> </ul>"""
    ml_framework: NotRequired["capo_sagemaker.types.ml_framework.MLFramework"]
    """<p>The machine learning framework vended in the image version.</p>"""
    programming_lang: NotRequired[
        "capo_sagemaker.types.programming_lang.ProgrammingLang"
    ]
    """<p>The supported programming language and its version.</p>"""
    processor: NotRequired["capo_sagemaker.types.processor.Processor"]
    """<p>Indicates CPU or GPU compatibility.</p> <ul> <li> <p> <code>CPU</code>: The image version is compatible with CPU.</p> </li> <li> <p> <code>GPU</code>: The image version is compatible with GPU.</p> </li> </ul>"""
    horovod: NotRequired["capo_sagemaker.types.horovod.Horovod"]
    """<p>Indicates Horovod compatibility.</p>"""
    release_notes: NotRequired["capo_sagemaker.types.release_notes.ReleaseNotes"]
    """<p>The maintainer description of the image version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeImageVersionResponse:
    out: DescribeImageVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("BaseImage") is not None:
        out["base_image"] = data["BaseImage"]
    if data.get("ContainerImage") is not None:
        out["container_image"] = data["ContainerImage"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ImageArn") is not None:
        out["image_arn"] = data["ImageArn"]
    if data.get("ImageVersionArn") is not None:
        out["image_version_arn"] = data["ImageVersionArn"]
    if data.get("ImageVersionStatus") is not None:
        import capo_sagemaker.types.image_version_status

        out["image_version_status"] = (
            capo_sagemaker.types.image_version_status._deserialize_aws_json_1_1(
                data["ImageVersionStatus"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("VendorGuidance") is not None:
        import capo_sagemaker.types.vendor_guidance

        out["vendor_guidance"] = (
            capo_sagemaker.types.vendor_guidance._deserialize_aws_json_1_1(
                data["VendorGuidance"]
            )
        )
    if data.get("JobType") is not None:
        import capo_sagemaker.types.job_type

        out["job_type"] = capo_sagemaker.types.job_type._deserialize_aws_json_1_1(
            data["JobType"]
        )
    if data.get("MLFramework") is not None:
        out["ml_framework"] = data["MLFramework"]
    if data.get("ProgrammingLang") is not None:
        out["programming_lang"] = data["ProgrammingLang"]
    if data.get("Processor") is not None:
        import capo_sagemaker.types.processor

        out["processor"] = capo_sagemaker.types.processor._deserialize_aws_json_1_1(
            data["Processor"]
        )
    if data.get("Horovod") is not None:
        out["horovod"] = data["Horovod"]
    if data.get("ReleaseNotes") is not None:
        out["release_notes"] = data["ReleaseNotes"]
    return out
