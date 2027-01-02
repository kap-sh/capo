"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAclGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.document_acl_group

DocumentAclGroups: TypeAlias = list[
    "capo_qbusiness.types.document_acl_group.DocumentAclGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentAclGroups:
    import capo_qbusiness.types.document_acl_group

    out: DocumentAclGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.document_acl_group._deserialize_json(item))
    return out
