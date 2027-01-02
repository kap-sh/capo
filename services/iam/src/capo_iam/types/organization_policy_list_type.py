"""Generated from Smithy shape ``com.amazonaws.iam#OrganizationPolicyListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam.types.ordered_organization_policy_type

OrganizationPolicyListType: TypeAlias = list[
    "capo_iam.types.ordered_organization_policy_type.OrderedOrganizationPolicyType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: OrganizationPolicyListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.ordered_organization_policy_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.ordered_organization_policy_type._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: OrganizationPolicyListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_iam.types.ordered_organization_policy_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.ordered_organization_policy_type._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
