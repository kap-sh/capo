"""Generated from Smithy shape ``com.amazonaws.mgn#ListApplicationsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.application_i_ds_filter
    import capo_mgn.types.wave_i_ds_filter


class ListApplicationsRequestFilters(TypedDict, closed=True):
    application_i_ds: NotRequired[
        "capo_mgn.types.application_i_ds_filter.ApplicationIDsFilter"
    ]
    """<p>Filter applications list by application ID.</p>"""
    is_archived: NotRequired["bool"]
    """<p>Filter applications list by archival status.</p>"""
    wave_i_ds: NotRequired["capo_mgn.types.wave_i_ds_filter.WaveIDsFilter"]
    """<p>Filter applications list by wave ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListApplicationsRequestFilters) -> dict:
    out: dict = {}
    if "application_i_ds" in value:
        import capo_mgn.types.application_i_ds_filter

        out["applicationIDs"] = capo_mgn.types.application_i_ds_filter._serialize_json(
            value["application_i_ds"]
        )
    if "is_archived" in value:
        out["isArchived"] = value["is_archived"]
    if "wave_i_ds" in value:
        import capo_mgn.types.wave_i_ds_filter

        out["waveIDs"] = capo_mgn.types.wave_i_ds_filter._serialize_json(
            value["wave_i_ds"]
        )
    return out
