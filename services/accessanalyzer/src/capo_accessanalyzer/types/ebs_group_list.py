"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#EbsGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.ebs_group

EbsGroupList: TypeAlias = list["capo_accessanalyzer.types.ebs_group.EbsGroup"]


# --- restJson1 ser/de ---
def _serialize_json(value: EbsGroupList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EbsGroupList:
    return [item for item in data if item is not None]
