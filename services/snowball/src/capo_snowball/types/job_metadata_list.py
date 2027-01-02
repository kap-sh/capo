"""Generated from Smithy shape ``com.amazonaws.snowball#JobMetadataList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_snowball.types.job_metadata

JobMetadataList: TypeAlias = list["capo_snowball.types.job_metadata.JobMetadata"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> JobMetadataList:
    import capo_snowball.types.job_metadata

    out: JobMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.job_metadata._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> JobMetadataList:
    import capo_snowball.types.job_metadata

    out: JobMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.job_metadata._deserialize_cbor(item))
    return out


def _redact_sensitive(value: JobMetadataList) -> list[Any]:
    import capo_snowball.types.job_metadata

    return [capo_snowball.types.job_metadata._redact_sensitive(item) for item in value]
