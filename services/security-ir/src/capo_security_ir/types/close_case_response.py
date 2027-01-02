"""Generated from Smithy shape ``com.amazonaws.securityir#CloseCaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_security_ir.types.case_status


class CloseCaseResponse(TypedDict, closed=True):
    case_status: NotRequired["capo_security_ir.types.case_status.CaseStatus"]
    """<p>A response element providing responses for requests to CloseCase. This element responds <code>Closed </code> if successful. </p>"""
    closed_date: NotRequired["datetime.datetime"]
    """<p>A response element providing responses for requests to CloseCase. This element responds with the ISO-8601 formatted timestamp of the moment when the case was closed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CloseCaseResponse:
    out: CloseCaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("caseStatus") is not None:
        import capo_security_ir.types.case_status

        out["case_status"] = capo_security_ir.types.case_status._deserialize_json(
            data["caseStatus"]
        )
    if data.get("closedDate") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["closed_date"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["closedDate"]
            )
        )
    return out
