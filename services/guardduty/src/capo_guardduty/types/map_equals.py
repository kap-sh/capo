"""Generated from Smithy shape ``com.amazonaws.guardduty#MapEquals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.scan_condition_pair

MapEquals: TypeAlias = list[
    "capo_guardduty.types.scan_condition_pair.ScanConditionPair"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MapEquals) -> list:
    import capo_guardduty.types.scan_condition_pair

    out: list = []
    for item in value:
        out.append(capo_guardduty.types.scan_condition_pair._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MapEquals:
    import capo_guardduty.types.scan_condition_pair

    out: MapEquals = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.scan_condition_pair._deserialize_json(item))
    return out
