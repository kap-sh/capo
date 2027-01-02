"""Generated from Smithy shape ``com.amazonaws.entityresolution#IdNamespaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.id_namespace_summary

IdNamespaceList: TypeAlias = list[
    "capo_entityresolution.types.id_namespace_summary.IdNamespaceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdNamespaceList:
    import capo_entityresolution.types.id_namespace_summary

    out: IdNamespaceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.id_namespace_summary._deserialize_json(item)
        )
    return out
