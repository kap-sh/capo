"""Generated from Smithy shape ``com.amazonaws.cloudfrontkeyvaluestore#DeleteKeyRequestsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudfront_keyvaluestore.types.delete_key_request_list_item

DeleteKeyRequestsList: TypeAlias = list[
    "capo_cloudfront_keyvaluestore.types.delete_key_request_list_item.DeleteKeyRequestListItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteKeyRequestsList) -> list:
    import capo_cloudfront_keyvaluestore.types.delete_key_request_list_item

    out: list = []
    for item in value:
        out.append(
            capo_cloudfront_keyvaluestore.types.delete_key_request_list_item._serialize_json(
                item
            )
        )
    return out
