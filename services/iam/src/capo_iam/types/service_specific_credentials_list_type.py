"""Generated from Smithy shape ``com.amazonaws.iam#ServiceSpecificCredentialsListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.service_specific_credential_metadata

ServiceSpecificCredentialsListType: TypeAlias = list[
    "capo_iam.types.service_specific_credential_metadata.ServiceSpecificCredentialMetadata"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ServiceSpecificCredentialsListType:
    import capo_iam.types.service_specific_credential_metadata

    out: ServiceSpecificCredentialsListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.service_specific_credential_metadata._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ServiceSpecificCredentialsListType:
    import capo_iam.types.service_specific_credential_metadata

    out: ServiceSpecificCredentialsListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.service_specific_credential_metadata._deserialize_query(
                child
            )
        )
    return out
