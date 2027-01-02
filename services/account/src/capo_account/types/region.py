"""Generated from Smithy shape ``com.amazonaws.account#Region``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.region_name
    import capo_account.types.region_opt_status


class Region(TypedDict, closed=True):
    region_name: NotRequired["capo_account.types.region_name.RegionName"]
    """<p>The Region code of a given Region (for example, <code>us-east-1</code>).</p>"""
    region_opt_status: NotRequired[
        "capo_account.types.region_opt_status.RegionOptStatus"
    ]
    """<p>One of potential statuses a Region can undergo (Enabled, Enabling, Disabled, Disabling, Enabled_By_Default).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Region:
    out: Region = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("RegionOptStatus") is not None:
        out["region_opt_status"] = data["RegionOptStatus"]
    return out
