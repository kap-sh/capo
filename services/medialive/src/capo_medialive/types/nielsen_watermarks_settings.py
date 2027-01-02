"""Generated from Smithy shape ``com.amazonaws.medialive#NielsenWatermarksSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.nielsen_cbet
    import capo_medialive.types.nielsen_naes_ii_nw
    import capo_medialive.types.nielsen_nw_only
    import capo_medialive.types.nielsen_watermarks_distribution_types


class NielsenWatermarksSettings(TypedDict, closed=True):
    nielsen_cbet_settings: NotRequired["capo_medialive.types.nielsen_cbet.NielsenCBET"]
    """Complete these fields only if you want to insert watermarks of type Nielsen CBET"""
    nielsen_distribution_type: NotRequired[
        "capo_medialive.types.nielsen_watermarks_distribution_types.NielsenWatermarksDistributionTypes"
    ]
    """Choose the distribution types that you want to assign to the watermarks: - PROGRAM_CONTENT - FINAL_DISTRIBUTOR"""
    nielsen_naes_ii_nw_settings: NotRequired[
        "capo_medialive.types.nielsen_naes_ii_nw.NielsenNaesIiNw"
    ]
    """Complete these fields only if you want to insert watermarks of type Nielsen NAES II (N2) and Nielsen NAES VI (NW)."""
    nielsen_nw_only_settings: NotRequired[
        "capo_medialive.types.nielsen_nw_only.NielsenNwOnly"
    ]
    """Complete these fields only if you want to insert watermarks of type Nielsen NAES VI (NW) only, without inserting NAES II (N2) watermarks."""


# --- restJson1 ser/de ---
def _serialize_json(value: NielsenWatermarksSettings) -> dict:
    out: dict = {}
    if "nielsen_cbet_settings" in value:
        import capo_medialive.types.nielsen_cbet

        out["nielsenCbetSettings"] = capo_medialive.types.nielsen_cbet._serialize_json(
            value["nielsen_cbet_settings"]
        )
    if "nielsen_distribution_type" in value:
        import capo_medialive.types.nielsen_watermarks_distribution_types

        out["nielsenDistributionType"] = (
            capo_medialive.types.nielsen_watermarks_distribution_types._serialize_json(
                value["nielsen_distribution_type"]
            )
        )
    if "nielsen_naes_ii_nw_settings" in value:
        import capo_medialive.types.nielsen_naes_ii_nw

        out["nielsenNaesIiNwSettings"] = (
            capo_medialive.types.nielsen_naes_ii_nw._serialize_json(
                value["nielsen_naes_ii_nw_settings"]
            )
        )
    if "nielsen_nw_only_settings" in value:
        import capo_medialive.types.nielsen_nw_only

        out["nielsenNwOnlySettings"] = (
            capo_medialive.types.nielsen_nw_only._serialize_json(
                value["nielsen_nw_only_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NielsenWatermarksSettings:
    out: NielsenWatermarksSettings = {}  # type: ignore[typeddict-item]
    if data.get("nielsenCbetSettings") is not None:
        import capo_medialive.types.nielsen_cbet

        out["nielsen_cbet_settings"] = (
            capo_medialive.types.nielsen_cbet._deserialize_json(
                data["nielsenCbetSettings"]
            )
        )
    if data.get("nielsenDistributionType") is not None:
        import capo_medialive.types.nielsen_watermarks_distribution_types

        out["nielsen_distribution_type"] = (
            capo_medialive.types.nielsen_watermarks_distribution_types._deserialize_json(
                data["nielsenDistributionType"]
            )
        )
    if data.get("nielsenNaesIiNwSettings") is not None:
        import capo_medialive.types.nielsen_naes_ii_nw

        out["nielsen_naes_ii_nw_settings"] = (
            capo_medialive.types.nielsen_naes_ii_nw._deserialize_json(
                data["nielsenNaesIiNwSettings"]
            )
        )
    if data.get("nielsenNwOnlySettings") is not None:
        import capo_medialive.types.nielsen_nw_only

        out["nielsen_nw_only_settings"] = (
            capo_medialive.types.nielsen_nw_only._deserialize_json(
                data["nielsenNwOnlySettings"]
            )
        )
    return out
