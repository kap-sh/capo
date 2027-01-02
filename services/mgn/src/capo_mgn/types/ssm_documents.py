"""Generated from Smithy shape ``com.amazonaws.mgn#SsmDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.ssm_document

SsmDocuments: TypeAlias = list["capo_mgn.types.ssm_document.SsmDocument"]


# --- restJson1 ser/de ---
def _serialize_json(value: SsmDocuments) -> list:
    import capo_mgn.types.ssm_document

    out: list = []
    for item in value:
        out.append(capo_mgn.types.ssm_document._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SsmDocuments:
    import capo_mgn.types.ssm_document

    out: SsmDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.ssm_document._deserialize_json(item))
    return out
