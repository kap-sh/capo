"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#EbsUserIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.ebs_user_id

EbsUserIdList: TypeAlias = list["capo_accessanalyzer.types.ebs_user_id.EbsUserId"]


# --- restJson1 ser/de ---
def _serialize_json(value: EbsUserIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EbsUserIdList:
    return [item for item in data if item is not None]
