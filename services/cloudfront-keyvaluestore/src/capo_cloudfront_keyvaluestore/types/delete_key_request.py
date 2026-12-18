"""Generated from Smithy shape ``com.amazonaws.cloudfrontkeyvaluestore#DeleteKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudfront_keyvaluestore.types.etag
    import capo_cloudfront_keyvaluestore.types.key
    import capo_cloudfront_keyvaluestore.types.kvs_arn


class DeleteKeyRequest(TypedDict, closed=True):
    kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN"
    """<p>The Amazon Resource Name (ARN) of the key value store.</p>"""
    key: "capo_cloudfront_keyvaluestore.types.key.Key"
    """<p>The key to delete.</p>"""
    if_match: "capo_cloudfront_keyvaluestore.types.etag.Etag"
    """<p>The current version (<code>ETag</code>) of the key value store that you are deleting keys from, which you can get by using the <code>DescribeKeyValueStore</code> API operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteKeyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteKeyRequest:
    out: DeleteKeyRequest = {}  # type: ignore[typeddict-item]
    if data.get("KvsARN") is not None:
        out["kvs_arn"] = data["KvsARN"]
    else:
        out["kvs_arn"] = ""
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    return out
