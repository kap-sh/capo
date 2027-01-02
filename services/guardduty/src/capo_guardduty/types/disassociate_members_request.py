"""Generated from Smithy shape ``com.amazonaws.guardduty#DisassociateMembersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_ids
    import capo_guardduty.types.detector_id


class DisassociateMembersRequest(TypedDict, closed=True):
    detector_id: "capo_guardduty.types.detector_id.DetectorId"
    """<p>The unique ID of the detector of the GuardDuty account whose members you want to disassociate from the administrator account.</p>"""
    account_ids: NotRequired["capo_guardduty.types.account_ids.AccountIds"]
    """<p>A list of account IDs of the GuardDuty member accounts that you want to disassociate from the administrator account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateMembersRequest) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_guardduty.types.account_ids

        out["accountIds"] = capo_guardduty.types.account_ids._serialize_json(
            value["account_ids"]
        )
    return out
