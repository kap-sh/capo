"""Generated from Smithy shape ``com.amazonaws.s3control#RegionReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.bucket_name
    import capo_s3_control.types.region_name


class RegionReport(TypedDict, closed=True):
    bucket: NotRequired["capo_s3_control.types.bucket_name.BucketName"]
    """<p>The name of the bucket.</p>"""
    region: NotRequired["capo_s3_control.types.region_name.RegionName"]
    """<p>The name of the Region.</p>"""
    bucket_account_id: NotRequired["capo_s3_control.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID that owns the Amazon S3 bucket that's associated with this Multi-Region Access Point.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> RegionReport:
    out: RegionReport = {}  # type: ignore[typeddict-item]
    child_bucket = el.find("Bucket")
    if child_bucket is not None:
        out["bucket"] = str(child_bucket.text or "")
    child_region = el.find("Region")
    if child_region is not None:
        out["region"] = str(child_region.text or "")
    child_bucket_account_id = el.find("BucketAccountId")
    if child_bucket_account_id is not None:
        out["bucket_account_id"] = str(child_bucket_account_id.text or "")
    return out
