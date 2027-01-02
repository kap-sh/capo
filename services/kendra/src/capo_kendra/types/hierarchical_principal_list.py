"""Generated from Smithy shape ``com.amazonaws.kendra#HierarchicalPrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.hierarchical_principal

HierarchicalPrincipalList: TypeAlias = list[
    "capo_kendra.types.hierarchical_principal.HierarchicalPrincipal"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HierarchicalPrincipalList) -> list:
    import capo_kendra.types.hierarchical_principal

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.hierarchical_principal._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> HierarchicalPrincipalList:
    import capo_kendra.types.hierarchical_principal

    out: HierarchicalPrincipalList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.hierarchical_principal._deserialize_aws_json_1_1(item)
        )
    return out
