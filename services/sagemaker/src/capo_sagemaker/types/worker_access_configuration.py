"""Generated from Smithy shape ``com.amazonaws.sagemaker#WorkerAccessConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.s3_presign


class WorkerAccessConfiguration(TypedDict, closed=True):
    s3_presign: NotRequired["capo_sagemaker.types.s3_presign.S3Presign"]
    """<p>Defines any Amazon S3 resource constraints.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkerAccessConfiguration) -> dict:
    out: dict = {}
    if "s3_presign" in value:
        import capo_sagemaker.types.s3_presign

        out["S3Presign"] = capo_sagemaker.types.s3_presign._serialize_aws_json_1_1(
            value["s3_presign"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> WorkerAccessConfiguration:
    out: WorkerAccessConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3Presign") is not None:
        import capo_sagemaker.types.s3_presign

        out["s3_presign"] = capo_sagemaker.types.s3_presign._deserialize_aws_json_1_1(
            data["S3Presign"]
        )
    return out
