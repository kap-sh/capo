"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListOfDiscardedFiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.s3_object

ListOfDiscardedFiles: TypeAlias = list["capo_lookoutequipment.types.s3_object.S3Object"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ListOfDiscardedFiles:
    import capo_lookoutequipment.types.s3_object

    out: ListOfDiscardedFiles = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.s3_object._deserialize_aws_json_1_0(item)
        )
    return out
