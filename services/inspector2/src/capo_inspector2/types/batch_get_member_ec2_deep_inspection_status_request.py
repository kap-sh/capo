"""Generated from Smithy shape ``com.amazonaws.inspector2#BatchGetMemberEc2DeepInspectionStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id_set


class BatchGetMemberEc2DeepInspectionStatusRequest(TypedDict, closed=True):
    account_ids: NotRequired["capo_inspector2.types.account_id_set.AccountIdSet"]
    """<p>The unique identifiers for the Amazon Web Services accounts to retrieve Amazon Inspector deep inspection activation status for. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetMemberEc2DeepInspectionStatusRequest) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_inspector2.types.account_id_set

        out["accountIds"] = capo_inspector2.types.account_id_set._serialize_json(
            value["account_ids"]
        )
    return out
