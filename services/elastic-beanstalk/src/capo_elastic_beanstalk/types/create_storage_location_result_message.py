"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#CreateStorageLocationResultMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.s3_bucket


class CreateStorageLocationResultMessage(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_elastic_beanstalk.types.s3_bucket.S3Bucket"]
    """<p>The name of the Amazon S3 bucket created.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateStorageLocationResultMessage:
    out: CreateStorageLocationResultMessage = {}  # type: ignore[typeddict-item]
    child_s3_bucket = el.find("S3Bucket")
    if child_s3_bucket is not None:
        out["s3_bucket"] = str(child_s3_bucket.text or "")
    return out
