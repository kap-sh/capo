"""Generated from Smithy shape ``com.amazonaws.securityagent#DocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.document_info

DocumentList: TypeAlias = list["capo_securityagent.types.document_info.DocumentInfo"]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentList) -> list:
    import capo_securityagent.types.document_info

    out: list = []
    for item in value:
        out.append(capo_securityagent.types.document_info._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DocumentList:
    import capo_securityagent.types.document_info

    out: DocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.document_info._deserialize_json(item))
    return out
