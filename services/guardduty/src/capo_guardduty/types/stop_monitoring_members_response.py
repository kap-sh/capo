"""Generated from Smithy shape ``com.amazonaws.guardduty#StopMonitoringMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.unprocessed_accounts


class StopMonitoringMembersResponse(TypedDict, closed=True):
    unprocessed_accounts: NotRequired[
        "capo_guardduty.types.unprocessed_accounts.UnprocessedAccounts"
    ]
    """<p>A list of objects that contain an accountId for each account that could not be processed, and a result string that indicates why the account was not processed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StopMonitoringMembersResponse:
    out: StopMonitoringMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("unprocessedAccounts") is not None:
        import capo_guardduty.types.unprocessed_accounts

        out["unprocessed_accounts"] = (
            capo_guardduty.types.unprocessed_accounts._deserialize_json(
                data["unprocessedAccounts"]
            )
        )
    return out
