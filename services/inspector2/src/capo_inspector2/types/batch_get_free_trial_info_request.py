"""Generated from Smithy shape ``com.amazonaws.inspector2#BatchGetFreeTrialInfoRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.metering_account_id_list


class BatchGetFreeTrialInfoRequest(TypedDict, closed=True):
    account_ids: "capo_inspector2.types.metering_account_id_list.MeteringAccountIdList"
    """<p>The account IDs to get free trial status for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetFreeTrialInfoRequest) -> dict:
    out: dict = {}
    import capo_inspector2.types.metering_account_id_list

    out["accountIds"] = capo_inspector2.types.metering_account_id_list._serialize_json(
        value["account_ids"]
    )
    return out
