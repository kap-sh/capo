"""Generated from Smithy shape ``com.amazonaws.inspector2#UsageTotal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.metering_account_id
    import capo_inspector2.types.usage_list


class UsageTotal(TypedDict, closed=True):
    account_id: NotRequired[
        "capo_inspector2.types.metering_account_id.MeteringAccountId"
    ]
    """<p>The account ID of the account that usage data was retrieved for.</p>"""
    usage: NotRequired["capo_inspector2.types.usage_list.UsageList"]
    """<p>An object representing the total usage for an account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageTotal:
    out: UsageTotal = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("usage") is not None:
        import capo_inspector2.types.usage_list

        out["usage"] = capo_inspector2.types.usage_list._deserialize_json(data["usage"])
    return out
