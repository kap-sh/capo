"""Generated from Smithy shape ``com.amazonaws.macie2#AutomatedDiscoveryAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.automated_discovery_account_status


class AutomatedDiscoveryAccount(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services account ID for the account.</p>"""
    status: NotRequired[
        "capo_macie2.types.automated_discovery_account_status.AutomatedDiscoveryAccountStatus"
    ]
    """<p>The current status of automated sensitive data discovery for the account. Possible values are: ENABLED, perform automated sensitive data discovery activities for the account; and, DISABLED, don't perform automated sensitive data discovery activities for the account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedDiscoveryAccount:
    out: AutomatedDiscoveryAccount = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("status") is not None:
        import capo_macie2.types.automated_discovery_account_status

        out["status"] = (
            capo_macie2.types.automated_discovery_account_status._deserialize_json(
                data["status"]
            )
        )
    return out
