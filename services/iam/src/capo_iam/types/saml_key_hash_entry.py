"""Generated from Smithy shape ``com.amazonaws.iam#SAMLKeyHashEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.key_hash_list_type
    import capo_iam.types.saml_issuer_url_type


class SAMLKeyHashEntry(TypedDict, closed=True):
    issuer_url: NotRequired["capo_iam.types.saml_issuer_url_type.SAMLIssuerURLType"]
    """<p>The issuer URL of the SAML identity provider that the key hashes are associated with.</p>"""
    key_hashes: NotRequired["capo_iam.types.key_hash_list_type.KeyHashListType"]
    """<p>The list of key hashes for the SAML identity provider issuer.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SAMLKeyHashEntry:
    out: SAMLKeyHashEntry = {}  # type: ignore[typeddict-item]
    child_issuer_url = el.find("IssuerURL")
    if child_issuer_url is not None:
        out["issuer_url"] = str(child_issuer_url.text or "")
    child_key_hashes = el.find("KeyHashes")
    if child_key_hashes is not None:
        import capo_iam.types.key_hash_list_type

        out["key_hashes"] = capo_iam.types.key_hash_list_type._deserialize_query(
            child_key_hashes
        )
    return out
