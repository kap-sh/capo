"""Generated from Smithy shape ``com.amazonaws.pinpointemail#IspNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.isp_name

IspNameList: TypeAlias = list["capo_pinpoint_email.types.isp_name.IspName"]


# --- restJson1 ser/de ---
def _serialize_json(value: IspNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> IspNameList:
    return [item for item in data if item is not None]
