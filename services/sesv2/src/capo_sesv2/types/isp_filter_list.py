"""Generated from Smithy shape ``com.amazonaws.sesv2#IspFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.isp

IspFilterList: TypeAlias = list["capo_sesv2.types.isp.Isp"]


# --- restJson1 ser/de ---
def _serialize_json(value: IspFilterList) -> list:
    return list(value)


def _deserialize_json(data: list) -> IspFilterList:
    return [item for item in data if item is not None]
