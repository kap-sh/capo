"""Generated from Smithy shape ``com.amazonaws.snowball#DescribeJobResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.job_metadata
    import capo_snowball.types.job_metadata_list


class DescribeJobResult(TypedDict, closed=True):
    job_metadata: NotRequired["capo_snowball.types.job_metadata.JobMetadata"]
    """<p>Information about a specific job, including shipping information, job status, and other important metadata.</p>"""
    sub_job_metadata: NotRequired[
        "capo_snowball.types.job_metadata_list.JobMetadataList"
    ]
    """<p>Information about a specific job part (in the case of an export job), including shipping information, job status, and other important metadata.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeJobResult:
    out: DescribeJobResult = {}  # type: ignore[typeddict-item]
    if data.get("JobMetadata") is not None:
        import capo_snowball.types.job_metadata

        out["job_metadata"] = (
            capo_snowball.types.job_metadata._deserialize_aws_json_1_1(
                data["JobMetadata"]
            )
        )
    if data.get("SubJobMetadata") is not None:
        import capo_snowball.types.job_metadata_list

        out["sub_job_metadata"] = (
            capo_snowball.types.job_metadata_list._deserialize_aws_json_1_1(
                data["SubJobMetadata"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeJobResult:
    out: DescribeJobResult = {}  # type: ignore[typeddict-item]
    if data.get("JobMetadata") is not None:
        import capo_snowball.types.job_metadata

        out["job_metadata"] = capo_snowball.types.job_metadata._deserialize_cbor(
            data["JobMetadata"]
        )
    if data.get("SubJobMetadata") is not None:
        import capo_snowball.types.job_metadata_list

        out["sub_job_metadata"] = (
            capo_snowball.types.job_metadata_list._deserialize_cbor(
                data["SubJobMetadata"]
            )
        )
    return out


def _redact_sensitive(value: DescribeJobResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job_metadata" in value:
        import capo_snowball.types.job_metadata

        out["job_metadata"] = capo_snowball.types.job_metadata._redact_sensitive(
            value["job_metadata"]
        )
    if "sub_job_metadata" in value:
        import capo_snowball.types.job_metadata_list

        out["sub_job_metadata"] = (
            capo_snowball.types.job_metadata_list._redact_sensitive(
                value["sub_job_metadata"]
            )
        )
    return out
