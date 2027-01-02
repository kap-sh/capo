"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateKeyValueStoreResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.key_value_store
    import capo_cloudfront.types.string


class UpdateKeyValueStoreResult(TypedDict, closed=True):
    key_value_store: NotRequired["capo_cloudfront.types.key_value_store.KeyValueStore"]
    """<p>The resulting key value store to update.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The <code>ETag</code> of the resulting key value store.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UpdateKeyValueStoreResult:
    out: UpdateKeyValueStoreResult = {}  # type: ignore[typeddict-item]
    child_key_value_store = el.find("KeyValueStore")
    if child_key_value_store is not None:
        import capo_cloudfront.types.key_value_store

        out["key_value_store"] = capo_cloudfront.types.key_value_store._deserialize_xml(
            child_key_value_store
        )
    return out
