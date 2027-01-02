"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CollaborationIdNamespaceAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_id_namespace_association_summary

CollaborationIdNamespaceAssociationSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.collaboration_id_namespace_association_summary.CollaborationIdNamespaceAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationIdNamespaceAssociationSummaryList:
    import capo_cleanrooms.types.collaboration_id_namespace_association_summary

    out: CollaborationIdNamespaceAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.collaboration_id_namespace_association_summary._deserialize_json(
                item
            )
        )
    return out
