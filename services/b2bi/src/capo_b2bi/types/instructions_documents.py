"""Generated from Smithy shape ``com.amazonaws.b2bi#InstructionsDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_b2bi.types.s3_location

InstructionsDocuments: TypeAlias = list["capo_b2bi.types.s3_location.S3Location"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstructionsDocuments) -> list:
    import capo_b2bi.types.s3_location

    out: list = []
    for item in value:
        out.append(capo_b2bi.types.s3_location._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> InstructionsDocuments:
    import capo_b2bi.types.s3_location

    out: InstructionsDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_b2bi.types.s3_location._deserialize_aws_json_1_0(item))
    return out
