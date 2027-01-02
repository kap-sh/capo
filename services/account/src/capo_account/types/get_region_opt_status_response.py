"""Generated from Smithy shape ``com.amazonaws.account#GetRegionOptStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.region_name
    import capo_account.types.region_opt_status


class GetRegionOptStatusResponse(TypedDict, closed=True):
    region_name: NotRequired["capo_account.types.region_name.RegionName"]
    """<p>The Region code that was passed in.</p>"""
    region_opt_status: NotRequired[
        "capo_account.types.region_opt_status.RegionOptStatus"
    ]
    """<p>One of the potential statuses a Region can undergo (Enabled, Enabling, Disabled, Disabling, Enabled_By_Default).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRegionOptStatusResponse:
    out: GetRegionOptStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("RegionOptStatus") is not None:
        out["region_opt_status"] = data["RegionOptStatus"]
    return out
