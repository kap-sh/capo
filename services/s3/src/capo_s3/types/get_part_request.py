"""Generated from Smithy shape ``com.amazonaws.s3#GetPartRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.bucket_name
    import capo_s3.types.checksum_mode
    import capo_s3.types.multipart_upload_id
    import capo_s3.types.object_key
    import capo_s3.types.part_number
    import capo_s3.types.range
    import capo_s3.types.request_payer


class GetPartRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p>The name of the bucket containing the part to retrieve.</p>"""
    key: "capo_s3.types.object_key.ObjectKey"
    """<p>Object key for which the multipart upload was initiated.</p>"""
    range: NotRequired["capo_s3.types.range.Range"]
    """<p>Downloads the specified byte range of a part. For more information about the HTTP Range header, see <a href="https://www.rfc-editor.org/rfc/rfc9110.html#name-range">https://www.rfc-editor.org/rfc/rfc9110.html#name-range</a>.</p> <note> <p>Amazon S3 doesn't support retrieving multiple ranges of data per <code>GetPart</code> request.</p> </note>"""
    request_payer: NotRequired["capo_s3.types.request_payer.RequestPayer"]
    upload_id: "capo_s3.types.multipart_upload_id.MultipartUploadId"
    """<p>Upload ID identifying the multipart upload to retrieve the specified part from.</p>"""
    part_number: "capo_s3.types.part_number.PartNumber"
    """<p>Part number of the part to retrieve. This is a positive integer between 1 and 10,000.</p>"""
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p>The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code <code>403 Forbidden</code> (access denied).</p>"""
    checksum_mode: NotRequired["capo_s3.types.checksum_mode.ChecksumMode"]
    """<p>To retrieve the checksum, this mode must be enabled.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: GetPartRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> GetPartRequest:
    out: GetPartRequest = {}  # type: ignore[typeddict-item]
    child_bucket = el.find("Bucket")
    if child_bucket is not None:
        out["bucket"] = str(child_bucket.text or "")
    else:
        out["bucket"] = ""
    child_key = el.find("Key")
    if child_key is not None:
        out["key"] = str(child_key.text or "")
    else:
        out["key"] = ""
    child_upload_id = el.find("UploadId")
    if child_upload_id is not None:
        out["upload_id"] = str(child_upload_id.text or "")
    else:
        out["upload_id"] = ""
    child_part_number = el.find("PartNumber")
    if child_part_number is not None:
        out["part_number"] = int(child_part_number.text or "")
    else:
        out["part_number"] = 0
    return out
