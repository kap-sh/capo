"""Generated from Smithy shape ``com.amazonaws.securityhub#AdjustmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.adjustment

AdjustmentList: TypeAlias = list["capo_securityhub.types.adjustment.Adjustment"]


# --- restJson1 ser/de ---
def _serialize_json(value: AdjustmentList) -> list:
    import capo_securityhub.types.adjustment

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.adjustment._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AdjustmentList:
    import capo_securityhub.types.adjustment

    out: AdjustmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.adjustment._deserialize_json(item))
    return out
