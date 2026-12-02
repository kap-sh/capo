"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityProviderListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_provider_list_entry

workloadIdentityProviderListType: TypeAlias = list[
    "capo_iam.types.workload_identity_provider_list_entry.WorkloadIdentityProviderListEntry"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: workloadIdentityProviderListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.workload_identity_provider_list_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.workload_identity_provider_list_entry.serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def deserialize_query(el: Element) -> workloadIdentityProviderListType:
    import capo_iam.types.workload_identity_provider_list_entry

    out: workloadIdentityProviderListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.workload_identity_provider_list_entry.deserialize_query(
                child
            )
        )
    return out


def serialize_query_flat(
    value: workloadIdentityProviderListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.workload_identity_provider_list_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.workload_identity_provider_list_entry.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(
    parent: Element, tag: str
) -> workloadIdentityProviderListType:
    import capo_iam.types.workload_identity_provider_list_entry

    out: workloadIdentityProviderListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.workload_identity_provider_list_entry.deserialize_query(
                child
            )
        )
    return out
