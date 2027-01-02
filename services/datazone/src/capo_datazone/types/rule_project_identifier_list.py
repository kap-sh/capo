"""Generated from Smithy shape ``com.amazonaws.datazone#RuleProjectIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.project_id

RuleProjectIdentifierList: TypeAlias = list["capo_datazone.types.project_id.ProjectId"]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleProjectIdentifierList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RuleProjectIdentifierList:
    return [item for item in data if item is not None]
