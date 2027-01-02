"""Generated from Smithy shape ``com.amazonaws.cloudfront#KGKeyPairIds``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.key_pair_ids
    import capo_cloudfront.types.string


class KGKeyPairIds(TypedDict, closed=True):
    key_group_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The identifier of the key group that contains the public keys.</p>"""
    key_pair_ids: NotRequired["capo_cloudfront.types.key_pair_ids.KeyPairIds"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> KGKeyPairIds:
    out: KGKeyPairIds = {}  # type: ignore[typeddict-item]
    child_key_group_id = el.find("KeyGroupId")
    if child_key_group_id is not None:
        out["key_group_id"] = str(child_key_group_id.text or "")
    child_key_pair_ids = el.find("KeyPairIds")
    if child_key_pair_ids is not None:
        import capo_cloudfront.types.key_pair_ids

        out["key_pair_ids"] = capo_cloudfront.types.key_pair_ids._deserialize_xml(
            child_key_pair_ids
        )
    return out
