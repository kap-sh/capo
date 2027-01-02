"""Generated from Smithy shape ``com.amazonaws.uxc#UpdateAccountCustomizationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_uxc.types.account_color
    import capo_uxc.types.regions_list
    import capo_uxc.types.service_list


class UpdateAccountCustomizationsOutput(TypedDict, closed=True):
    account_color: NotRequired["capo_uxc.types.account_color.AccountColor"]
    """<p>The current account color preference after the update.</p>"""
    visible_services: NotRequired["capo_uxc.types.service_list.ServiceList"]
    """<p>The current list of visible service identifiers after the update.</p>"""
    visible_regions: NotRequired["capo_uxc.types.regions_list.RegionsList"]
    """<p>The current list of visible Region codes after the update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAccountCustomizationsOutput:
    out: UpdateAccountCustomizationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("accountColor") is not None:
        import capo_uxc.types.account_color

        out["account_color"] = capo_uxc.types.account_color._deserialize_json(
            data["accountColor"]
        )
    if data.get("visibleServices") is not None:
        import capo_uxc.types.service_list

        out["visible_services"] = capo_uxc.types.service_list._deserialize_json(
            data["visibleServices"]
        )
    if data.get("visibleRegions") is not None:
        import capo_uxc.types.regions_list

        out["visible_regions"] = capo_uxc.types.regions_list._deserialize_json(
            data["visibleRegions"]
        )
    return out
