"""Generated from Smithy shape ``com.amazonaws.mgn#ListWavesRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.wave_i_ds_filter


class ListWavesRequestFilters(TypedDict, closed=True):
    wave_i_ds: NotRequired["capo_mgn.types.wave_i_ds_filter.WaveIDsFilter"]
    """<p>Filter waves list by wave ID.</p>"""
    is_archived: NotRequired["bool"]
    """<p>Filter waves list by archival status.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListWavesRequestFilters) -> dict:
    out: dict = {}
    if "wave_i_ds" in value:
        import capo_mgn.types.wave_i_ds_filter

        out["waveIDs"] = capo_mgn.types.wave_i_ds_filter._serialize_json(
            value["wave_i_ds"]
        )
    if "is_archived" in value:
        out["isArchived"] = value["is_archived"]
    return out
