"""Generated from Smithy shape ``com.amazonaws.s3#ListObjectVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.bucket_name
    import capo_s3.types.delimiter
    import capo_s3.types.encoding_type
    import capo_s3.types.key_marker
    import capo_s3.types.max_keys
    import capo_s3.types.optional_object_attributes_list
    import capo_s3.types.prefix
    import capo_s3.types.request_payer
    import capo_s3.types.version_id_marker


class ListObjectVersionsRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p>The bucket name that contains the objects. </p>"""
    delimiter: NotRequired["capo_s3.types.delimiter.Delimiter"]
    """<p>A delimiter is a character that you specify to group keys. All keys that contain the same string between the <code>prefix</code> and the first occurrence of the delimiter are grouped under a single result element in <code>CommonPrefixes</code>. These groups are counted as one result against the <code>max-keys</code> limitation. These keys are not returned elsewhere in the response.</p> <p> <code>CommonPrefixes</code> is filtered out from results if it is not lexicographically greater than the key-marker.</p>"""
    encoding_type: NotRequired["capo_s3.types.encoding_type.EncodingType"]
    key_marker: NotRequired["capo_s3.types.key_marker.KeyMarker"]
    """<p>Specifies the key to start with when listing objects in a bucket.</p>"""
    max_keys: NotRequired["capo_s3.types.max_keys.MaxKeys"]
    """<p>Sets the maximum number of keys returned in the response. By default, the action returns up to 1,000 key names. The response might contain fewer keys but will never contain more. If additional keys satisfy the search criteria, but were not returned because <code>max-keys</code> was exceeded, the response contains <code><isTruncated>true</isTruncated></code>. To return the additional keys, see <code>key-marker</code> and <code>version-id-marker</code>.</p>"""
    prefix: NotRequired["capo_s3.types.prefix.Prefix"]
    """<p>Use this parameter to select only those keys that begin with the specified prefix. You can use prefixes to separate a bucket into different groupings of keys. (You can think of using <code>prefix</code> to make groups in the same way that you'd use a folder in a file system.) You can use <code>prefix</code> with <code>delimiter</code> to roll up numerous objects into a single result under <code>CommonPrefixes</code>. </p>"""
    version_id_marker: NotRequired["capo_s3.types.version_id_marker.VersionIdMarker"]
    """<p>Specifies the object version you want to start listing from.</p>"""
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p>The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code <code>403 Forbidden</code> (access denied).</p>"""
    request_payer: NotRequired["capo_s3.types.request_payer.RequestPayer"]
    optional_object_attributes: NotRequired[
        "capo_s3.types.optional_object_attributes_list.OptionalObjectAttributesList"
    ]
    """<p>Specifies the optional fields that you want returned in the response. Fields that you do not specify are not returned.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: ListObjectVersionsRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListObjectVersionsRequest:
    out: ListObjectVersionsRequest = {}  # type: ignore[typeddict-item]
    child_bucket = el.find("Bucket")
    if child_bucket is not None:
        out["bucket"] = str(child_bucket.text or "")
    else:
        out["bucket"] = ""
    child_delimiter = el.find("Delimiter")
    if child_delimiter is not None:
        out["delimiter"] = str(child_delimiter.text or "")
    child_encoding_type = el.find("EncodingType")
    if child_encoding_type is not None:
        import capo_s3.types.encoding_type

        out["encoding_type"] = capo_s3.types.encoding_type.deserialize_xml(
            child_encoding_type
        )
    child_key_marker = el.find("KeyMarker")
    if child_key_marker is not None:
        out["key_marker"] = str(child_key_marker.text or "")
    child_max_keys = el.find("MaxKeys")
    if child_max_keys is not None:
        out["max_keys"] = int(child_max_keys.text or "")
    child_prefix = el.find("Prefix")
    if child_prefix is not None:
        out["prefix"] = str(child_prefix.text or "")
    child_version_id_marker = el.find("VersionIdMarker")
    if child_version_id_marker is not None:
        out["version_id_marker"] = str(child_version_id_marker.text or "")
    return out
