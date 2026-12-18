"""Generated from Smithy shape ``com.amazonaws.cloudfrontkeyvaluestore#DescribeKeyValueStoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudfront_keyvaluestore.types.kvs_arn


class DescribeKeyValueStoreRequest(TypedDict, closed=True):
    kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN"
    """<p>The Amazon Resource Name (ARN) of the key value store.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeKeyValueStoreRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeKeyValueStoreRequest:
    out: DescribeKeyValueStoreRequest = {}  # type: ignore[typeddict-item]
    if data.get("KvsARN") is not None:
        out["kvs_arn"] = data["KvsARN"]
    else:
        out["kvs_arn"] = ""
    return out
