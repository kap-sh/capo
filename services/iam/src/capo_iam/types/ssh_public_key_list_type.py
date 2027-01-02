"""Generated from Smithy shape ``com.amazonaws.iam#SSHPublicKeyListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.ssh_public_key_metadata

SSHPublicKeyListType: TypeAlias = list[
    "capo_iam.types.ssh_public_key_metadata.SSHPublicKeyMetadata"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SSHPublicKeyListType:
    import capo_iam.types.ssh_public_key_metadata

    out: SSHPublicKeyListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.ssh_public_key_metadata._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SSHPublicKeyListType:
    import capo_iam.types.ssh_public_key_metadata

    out: SSHPublicKeyListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.ssh_public_key_metadata._deserialize_query(child))
    return out
