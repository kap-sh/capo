"""Generated from Smithy shape ``com.amazonaws.ssmguiconnect#S3Buckets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_guiconnect.types.s3_bucket

S3Buckets: TypeAlias = list["capo_ssm_guiconnect.types.s3_bucket.S3Bucket"]


# --- restJson1 ser/de ---
def _serialize_json(value: S3Buckets) -> list:
    import capo_ssm_guiconnect.types.s3_bucket

    out: list = []
    for item in value:
        out.append(capo_ssm_guiconnect.types.s3_bucket._serialize_json(item))
    return out


def _deserialize_json(data: list) -> S3Buckets:
    import capo_ssm_guiconnect.types.s3_bucket

    out: S3Buckets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_guiconnect.types.s3_bucket._deserialize_json(item))
    return out
