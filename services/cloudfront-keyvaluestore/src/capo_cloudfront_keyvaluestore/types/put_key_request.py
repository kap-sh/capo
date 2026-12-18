"""Generated from Smithy shape ``com.amazonaws.cloudfrontkeyvaluestore#PutKeyRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudfront_keyvaluestore.types.etag
    import capo_cloudfront_keyvaluestore.types.key
    import capo_cloudfront_keyvaluestore.types.kvs_arn
    import capo_cloudfront_keyvaluestore.types.value


class PutKeyRequest(TypedDict, closed=True):
    key: "capo_cloudfront_keyvaluestore.types.key.Key"
    """<p>The key to put.</p>"""
    value: "capo_cloudfront_keyvaluestore.types.value.Value"
    """<p>The value to put.</p>"""
    kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN"
    """<p>The Amazon Resource Name (ARN) of the key value store.</p>"""
    if_match: "capo_cloudfront_keyvaluestore.types.etag.Etag"
    """<p>The current version (<code>ETag</code>) of the key value store that you are putting keys into, which you can get by using the <code>DescribeKeyValueStore</code> API operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutKeyRequest) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    return out


def deserialize_json(data: dict) -> PutKeyRequest:
    out: PutKeyRequest = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("KvsARN") is not None:
        out["kvs_arn"] = data["KvsARN"]
    else:
        out["kvs_arn"] = ""
    return out


def redact_sensitive(value: PutKeyRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
