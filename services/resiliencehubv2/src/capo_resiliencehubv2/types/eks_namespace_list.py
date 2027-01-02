"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#EksNamespaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.eks_namespace

EksNamespaceList: TypeAlias = list[
    "capo_resiliencehubv2.types.eks_namespace.EksNamespace"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EksNamespaceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EksNamespaceList:
    return [item for item in data if item is not None]
