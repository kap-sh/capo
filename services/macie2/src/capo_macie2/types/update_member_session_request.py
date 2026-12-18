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
def serialize_json(value: UpdateMemberSessionRequest) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_macie2.types.macie_status

        out["status"] = capo_macie2.types.macie_status.serialize_json(value["status"])
    return out


def deserialize_json(data: dict) -> UpdateMemberSessionRequest:
    out: UpdateMemberSessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("status") is not None:
        import capo_macie2.types.macie_status

        out["status"] = capo_macie2.types.macie_status.deserialize_json(data["status"])
    return out
