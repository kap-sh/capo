"""Generated from Smithy shape ``com.amazonaws.mgn#UnarchiveWaveRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.wave_id


class UnarchiveWaveRequest(TypedDict, closed=True):
    wave_id: "capo_mgn.types.wave_id.WaveID"
    """<p>Wave ID.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UnarchiveWaveRequest) -> dict:
    out: dict = {}
    out["waveID"] = value["wave_id"]
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out
