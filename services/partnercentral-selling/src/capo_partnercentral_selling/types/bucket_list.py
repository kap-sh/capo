"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BucketList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bucket

BucketList: TypeAlias = list["capo_partnercentral_selling.types.bucket.Bucket"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BucketList) -> list:
    import capo_partnercentral_selling.types.bucket

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.bucket.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> BucketList:
    import capo_partnercentral_selling.types.bucket

    out: BucketList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.bucket.deserialize_aws_json_1_0(item)
        )
    return out
