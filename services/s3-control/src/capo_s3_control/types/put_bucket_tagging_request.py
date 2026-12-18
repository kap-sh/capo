"""Generated from Smithy shape ``com.amazonaws.s3control#PutBucketTaggingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement
from capo_s3_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.bucket_name
    import capo_s3_control.types.tagging


class PutBucketTaggingRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the Outposts bucket.</p>"""
    bucket: "capo_s3_control.types.bucket_name.BucketName"
    """<p>The Amazon Resource Name (ARN) of the bucket.</p> <p>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.</p> <p>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format <code>arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name></code>. For example, to access the bucket <code>reports</code> through Outpost <code>my-outpost</code> owned by account <code>123456789012</code> in Region <code>us-west-2</code>, use the URL encoding of <code>arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports</code>. The value must be URL encoded. </p>"""
    tagging: "capo_s3_control.types.tagging.Tagging"
    """<p></p>"""


# --- restXml ser/de ---
def serialize_xml(value: PutBucketTaggingRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3_control.types.tagging

    capo_s3_control.types.tagging.serialize_xml(value["tagging"], el, "Tagging")


def deserialize_xml(el: Element) -> PutBucketTaggingRequest:
    out: PutBucketTaggingRequest = {}  # type: ignore[typeddict-item]
    child_bucket = el.find("Bucket")
    if child_bucket is not None:
        out["bucket"] = str(child_bucket.text or "")
    else:
        out["bucket"] = ""
    child_tagging = el.find("Tagging")
    if child_tagging is not None:
        import capo_s3_control.types.tagging

        out["tagging"] = capo_s3_control.types.tagging.deserialize_xml(child_tagging)
    else:
        raise DeserializationError("PutBucketTaggingRequest.tagging required")
    return out
