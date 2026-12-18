"""Generated from Smithy shape ``com.amazonaws.s3#ListObjectAnnotationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.annotation_prefix
    import capo_s3.types.bucket_name
    import capo_s3.types.max_annotation_results
    import capo_s3.types.object_key
    import capo_s3.types.object_version_id
    import capo_s3.types.request_payer
    import capo_s3.types.token


class ListObjectAnnotationsRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p>The name of the bucket that contains the object.</p>"""
    key: "capo_s3.types.object_key.ObjectKey"
    """<p>The object key.</p>"""
    version_id: NotRequired["capo_s3.types.object_version_id.ObjectVersionId"]
    """<p>The version ID of the object.</p>"""
    max_annotation_results: NotRequired[
        "capo_s3.types.max_annotation_results.MaxAnnotationResults"
    ]
    """<p>The maximum number of annotations to return in the response. Maximum is 1,000.</p>"""
    annotation_prefix: NotRequired["capo_s3.types.annotation_prefix.AnnotationPrefix"]
    """<p>Filter results to annotations whose name begins with the specified prefix.</p>"""
    continuation_token: NotRequired["capo_s3.types.token.Token"]
    """<p>Continuation token returned by a previous request to retrieve the next page.</p>"""
    request_payer: NotRequired["capo_s3.types.request_payer.RequestPayer"]
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p>The account ID of the expected bucket owner.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListObjectAnnotationsRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListObjectAnnotationsRequest:
    out: ListObjectAnnotationsRequest = {}  # type: ignore[typeddict-item]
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
    child_version_id = el.find("VersionId")
    if child_version_id is not None:
        out["version_id"] = str(child_version_id.text or "")
    child_max_annotation_results = el.find("MaxAnnotationResults")
    if child_max_annotation_results is not None:
        out["max_annotation_results"] = int(child_max_annotation_results.text or "")
    child_annotation_prefix = el.find("AnnotationPrefix")
    if child_annotation_prefix is not None:
        out["annotation_prefix"] = str(child_annotation_prefix.text or "")
    child_continuation_token = el.find("ContinuationToken")
    if child_continuation_token is not None:
        out["continuation_token"] = str(child_continuation_token.text or "")
    return out
