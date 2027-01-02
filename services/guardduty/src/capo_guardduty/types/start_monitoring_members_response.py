"""Generated from Smithy shape ``com.amazonaws.guardduty#StartMonitoringMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.unprocessed_accounts


class StartMonitoringMembersResponse(TypedDict, closed=True):
    unprocessed_accounts: NotRequired[
        "capo_guardduty.types.unprocessed_accounts.UnprocessedAccounts"
    ]
    """<p>A list of objects that contain the unprocessed account and a result string that explains why it was unprocessed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartMonitoringMembersResponse:
    out: StartMonitoringMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("unprocessedAccounts") is not None:
        import capo_guardduty.types.unprocessed_accounts

        out["unprocessed_accounts"] = (
            capo_guardduty.types.unprocessed_accounts._deserialize_json(
                data["unprocessedAccounts"]
            )
        )
    return out
