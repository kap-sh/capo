"""Generated from Smithy shape ``com.amazonaws.macie2#UpdateMemberSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.macie_status


class UpdateMemberSessionRequest(TypedDict, closed=True):
    id: "capo_macie2.types.__string.__string"
    """<p>The unique identifier for the Amazon Macie resource that the request applies to.</p>"""
    status: NotRequired["capo_macie2.types.macie_status.MacieStatus"]
    """<p>Specifies the new status for the account. Valid values are: ENABLED, resume all Amazon Macie activities for the account; and, PAUSED, suspend all Macie activities for the account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMemberSessionRequest) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_macie2.types.macie_status

        out["status"] = capo_macie2.types.macie_status._serialize_json(value["status"])
    return out
