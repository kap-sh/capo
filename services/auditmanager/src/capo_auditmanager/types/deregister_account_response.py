"""Generated from Smithy shape ``com.amazonaws.auditmanager#DeregisterAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.account_status


class DeregisterAccountResponse(TypedDict, closed=True):
    status: NotRequired["capo_auditmanager.types.account_status.AccountStatus"]
    """<p> The registration status of the account. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeregisterAccountResponse:
    out: DeregisterAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_auditmanager.types.account_status

        out["status"] = capo_auditmanager.types.account_status._deserialize_json(
            data["status"]
        )
    return out
