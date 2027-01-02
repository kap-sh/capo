"""Generated from Smithy shape ``com.amazonaws.guardduty#GetAdministratorAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.administrator


class GetAdministratorAccountResponse(TypedDict, closed=True):
    administrator: NotRequired["capo_guardduty.types.administrator.Administrator"]
    """<p>The administrator account details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAdministratorAccountResponse:
    out: GetAdministratorAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("administrator") is not None:
        import capo_guardduty.types.administrator

        out["administrator"] = capo_guardduty.types.administrator._deserialize_json(
            data["administrator"]
        )
    return out
