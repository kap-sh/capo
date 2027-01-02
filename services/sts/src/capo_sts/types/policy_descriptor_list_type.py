"""Generated from Smithy shape ``com.amazonaws.sts#policyDescriptorListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sts.types.policy_descriptor_type

policyDescriptorListType: TypeAlias = list[
    "capo_sts.types.policy_descriptor_type.PolicyDescriptorType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: policyDescriptorListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.policy_descriptor_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.policy_descriptor_type._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: policyDescriptorListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.policy_descriptor_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.policy_descriptor_type._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
