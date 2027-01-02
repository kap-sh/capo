"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ScteFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.scte_filter

ScteFilterList: TypeAlias = list["capo_mediapackagev2.types.scte_filter.ScteFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: ScteFilterList) -> list:
    import capo_mediapackagev2.types.scte_filter

    out: list = []
    for item in value:
        out.append(capo_mediapackagev2.types.scte_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ScteFilterList:
    import capo_mediapackagev2.types.scte_filter

    out: ScteFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackagev2.types.scte_filter._deserialize_json(item))
    return out
