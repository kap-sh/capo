"""Generated from Smithy shape ``com.amazonaws.iam#SAMLKeyHashListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.saml_key_hash_entry

SAMLKeyHashListType: TypeAlias = list[
    "capo_iam.types.saml_key_hash_entry.SAMLKeyHashEntry"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: SAMLKeyHashListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.saml_key_hash_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.saml_key_hash_entry.serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def deserialize_query(el: Element) -> SAMLKeyHashListType:
    import capo_iam.types.saml_key_hash_entry

    out: SAMLKeyHashListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.saml_key_hash_entry.deserialize_query(child))
    return out


def serialize_query_flat(
    value: SAMLKeyHashListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.saml_key_hash_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.saml_key_hash_entry.serialize_query(item, pairs, f"{prefix}.{n}")


def deserialize_query_flat(parent: Element, tag: str) -> SAMLKeyHashListType:
    import capo_iam.types.saml_key_hash_entry

    out: SAMLKeyHashListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.saml_key_hash_entry.deserialize_query(child))
    return out
