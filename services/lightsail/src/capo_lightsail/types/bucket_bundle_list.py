"""Generated from Smithy shape ``com.amazonaws.lightsail#BucketBundleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.bucket_bundle

BucketBundleList: TypeAlias = list["capo_lightsail.types.bucket_bundle.BucketBundle"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BucketBundleList:
    import capo_lightsail.types.bucket_bundle

    out: BucketBundleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.bucket_bundle._deserialize_aws_json_1_1(item))
    return out
