"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAclConditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.document_acl_condition

DocumentAclConditions: TypeAlias = list[
    "capo_qbusiness.types.document_acl_condition.DocumentAclCondition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentAclConditions:
    import capo_qbusiness.types.document_acl_condition

    out: DocumentAclConditions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.document_acl_condition._deserialize_json(item))
    return out
