"""Generated from Smithy shape ``com.amazonaws.iam#accessKeyMetadataListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.access_key_metadata

accessKeyMetadataListType: TypeAlias = list[
    "capo_iam.types.access_key_metadata.AccessKeyMetadata"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> accessKeyMetadataListType:
    import capo_iam.types.access_key_metadata

    out: accessKeyMetadataListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.access_key_metadata._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> accessKeyMetadataListType:
    import capo_iam.types.access_key_metadata

    out: accessKeyMetadataListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.access_key_metadata._deserialize_query(child))
    return out
