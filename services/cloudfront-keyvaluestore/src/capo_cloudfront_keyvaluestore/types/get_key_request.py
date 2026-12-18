"""Generated from Smithy shape ``com.amazonaws.cloudfrontkeyvaluestore#GetKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudfront_keyvaluestore.types.key
    import capo_cloudfront_keyvaluestore.types.kvs_arn


class GetKeyRequest(TypedDict, closed=True):
    kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN"
    """<p>The Amazon Resource Name (ARN) of the key value store.</p>"""
    key: "capo_cloudfront_keyvaluestore.types.key.Key"
    """<p>The key to get.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetKeyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetKeyRequest:
    out: GetKeyRequest = {}  # type: ignore[typeddict-item]
    if data.get("KvsARN") is not None:
        out["kvs_arn"] = data["KvsARN"]
    else:
        out["kvs_arn"] = ""
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    return out
