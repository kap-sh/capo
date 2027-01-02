"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketAccelerateConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.bucket_accelerate_status
    import capo_s3.types.request_charged


class GetBucketAccelerateConfigurationOutput(TypedDict, closed=True):
    status: NotRequired["capo_s3.types.bucket_accelerate_status.BucketAccelerateStatus"]
    """<p>The accelerate configuration of the bucket.</p>"""
    request_charged: NotRequired["capo_s3.types.request_charged.RequestCharged"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketAccelerateConfigurationOutput:
    out: GetBucketAccelerateConfigurationOutput = {}  # type: ignore[typeddict-item]
    child_status = el.find("Status")
    if child_status is not None:
        import capo_s3.types.bucket_accelerate_status

        out["status"] = capo_s3.types.bucket_accelerate_status._deserialize_xml(
            child_status
        )
    return out
