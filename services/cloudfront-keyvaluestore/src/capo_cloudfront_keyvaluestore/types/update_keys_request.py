"""Generated from Smithy shape ``com.amazonaws.cloudfrontkeyvaluestore#UpdateKeysRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudfront_keyvaluestore.types.delete_key_requests_list
    import capo_cloudfront_keyvaluestore.types.etag
    import capo_cloudfront_keyvaluestore.types.kvs_arn
    import capo_cloudfront_keyvaluestore.types.put_key_requests_list


class UpdateKeysRequest(TypedDict, closed=True):
    kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN"
    """<p>The Amazon Resource Name (ARN) of the key value store.</p>"""
    if_match: "capo_cloudfront_keyvaluestore.types.etag.Etag"
    """<p>The current version (<code>ETag</code>) of the key value store that you are updating keys of, which you can get by using the <code>DescribeKeyValueStore</code> API operation.</p>"""
    puts: NotRequired[
        "capo_cloudfront_keyvaluestore.types.put_key_requests_list.PutKeyRequestsList"
    ]
    """<p>List of key-value pairs to put.</p>"""
    deletes: NotRequired[
        "capo_cloudfront_keyvaluestore.types.delete_key_requests_list.DeleteKeyRequestsList"
    ]
    """<p>List of keys to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateKeysRequest) -> dict:
    out: dict = {}
    if "puts" in value:
        import capo_cloudfront_keyvaluestore.types.put_key_requests_list

        out["Puts"] = (
            capo_cloudfront_keyvaluestore.types.put_key_requests_list._serialize_json(
                value["puts"]
            )
        )
    if "deletes" in value:
        import capo_cloudfront_keyvaluestore.types.delete_key_requests_list

        out["Deletes"] = (
            capo_cloudfront_keyvaluestore.types.delete_key_requests_list._serialize_json(
                value["deletes"]
            )
        )
    return out


def _redact_sensitive(value: UpdateKeysRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "puts" in value:
        import capo_cloudfront_keyvaluestore.types.put_key_requests_list

        out["puts"] = (
            capo_cloudfront_keyvaluestore.types.put_key_requests_list._redact_sensitive(
                value["puts"]
            )
        )
    return out
