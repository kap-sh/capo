"""Generated from Smithy shape ``com.amazonaws.iam#SAMLKeyHashListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.saml_key_hash_entry

SAMLKeyHashListType: TypeAlias = list[
    "capo_iam.types.saml_key_hash_entry.SAMLKeyHashEntry"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SAMLKeyHashListType:
    import capo_iam.types.saml_key_hash_entry

    out: SAMLKeyHashListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.saml_key_hash_entry._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SAMLKeyHashListType:
    import capo_iam.types.saml_key_hash_entry

    out: SAMLKeyHashListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.saml_key_hash_entry._deserialize_query(child))
    return out
