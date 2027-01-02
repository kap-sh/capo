"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListPublicKeysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.public_key_list
    import capo_cloudtrail.types.string


class ListPublicKeysResponse(TypedDict, closed=True):
    public_key_list: NotRequired["capo_cloudtrail.types.public_key_list.PublicKeyList"]
    """<p>Contains an array of PublicKey objects.</p> <note> <p>The returned public keys may have validity time ranges that overlap.</p> </note>"""
    next_token: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>Reserved for future use.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPublicKeysResponse:
    out: ListPublicKeysResponse = {}  # type: ignore[typeddict-item]
    if data.get("PublicKeyList") is not None:
        import capo_cloudtrail.types.public_key_list

        out["public_key_list"] = (
            capo_cloudtrail.types.public_key_list._deserialize_aws_json_1_1(
                data["PublicKeyList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
