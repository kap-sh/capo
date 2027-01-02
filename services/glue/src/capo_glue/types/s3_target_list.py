"""Generated from Smithy shape ``com.amazonaws.glue#S3TargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.s3_target

S3TargetList: TypeAlias = list["capo_glue.types.s3_target.S3Target"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3TargetList) -> list:
    import capo_glue.types.s3_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.s3_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> S3TargetList:
    import capo_glue.types.s3_target

    out: S3TargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.s3_target._deserialize_aws_json_1_1(item))
    return out
