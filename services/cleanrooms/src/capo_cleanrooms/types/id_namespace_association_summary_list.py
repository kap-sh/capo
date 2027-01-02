"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IdNamespaceAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.id_namespace_association_summary

IdNamespaceAssociationSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.id_namespace_association_summary.IdNamespaceAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdNamespaceAssociationSummaryList:
    import capo_cleanrooms.types.id_namespace_association_summary

    out: IdNamespaceAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.id_namespace_association_summary._deserialize_json(
                item
            )
        )
    return out
