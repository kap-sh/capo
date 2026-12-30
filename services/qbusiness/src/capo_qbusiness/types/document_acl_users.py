"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAclUsers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.document_acl_user

DocumentAclUsers: TypeAlias = list[
    "capo_qbusiness.types.document_acl_user.DocumentAclUser"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DocumentAclUsers:
    import capo_qbusiness.types.document_acl_user

    out: DocumentAclUsers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.document_acl_user.deserialize_json(item))
    return out
