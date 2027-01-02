"""Generated from Smithy shape ``com.amazonaws.dataexchange#S3DataAccessDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.list_of__string


class S3DataAccessDetails(TypedDict, closed=True):
    key_prefixes: NotRequired["capo_dataexchange.types.list_of__string.ListOf__string"]
    """<p>A list of the key prefixes affected by this notification. This can have up to 50 entries.</p>"""
    keys: NotRequired["capo_dataexchange.types.list_of__string.ListOf__string"]
    """<p>A list of the keys affected by this notification. This can have up to 50 entries.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3DataAccessDetails) -> dict:
    out: dict = {}
    if "key_prefixes" in value:
        import capo_dataexchange.types.list_of__string

        out["KeyPrefixes"] = capo_dataexchange.types.list_of__string._serialize_json(
            value["key_prefixes"]
        )
    if "keys" in value:
        import capo_dataexchange.types.list_of__string

        out["Keys"] = capo_dataexchange.types.list_of__string._serialize_json(
            value["keys"]
        )
    return out
