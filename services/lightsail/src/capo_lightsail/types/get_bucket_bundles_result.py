"""Generated from Smithy shape ``com.amazonaws.lightsail#GetBucketBundlesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.bucket_bundle_list


class GetBucketBundlesResult(TypedDict, closed=True):
    bundles: NotRequired["capo_lightsail.types.bucket_bundle_list.BucketBundleList"]
    """<p>An object that describes bucket bundles.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBucketBundlesResult:
    out: GetBucketBundlesResult = {}  # type: ignore[typeddict-item]
    if data.get("bundles") is not None:
        import capo_lightsail.types.bucket_bundle_list

        out["bundles"] = (
            capo_lightsail.types.bucket_bundle_list._deserialize_aws_json_1_1(
                data["bundles"]
            )
        )
    return out
