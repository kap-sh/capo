"""Generated from Smithy shape ``com.amazonaws.b2bi#S3LocationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_b2bi.types.s3_location

S3LocationList: TypeAlias = list["capo_b2bi.types.s3_location.S3Location"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> S3LocationList:
    import capo_b2bi.types.s3_location

    out: S3LocationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_b2bi.types.s3_location._deserialize_aws_json_1_0(item))
    return out
