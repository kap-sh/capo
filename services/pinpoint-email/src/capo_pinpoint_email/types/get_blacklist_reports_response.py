"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetBlacklistReportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.blacklist_report


class GetBlacklistReportsResponse(TypedDict, closed=True):
    blacklist_report: "capo_pinpoint_email.types.blacklist_report.BlacklistReport"
    """<p>An object that contains information about a blacklist that one of your dedicated IP addresses appears on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBlacklistReportsResponse:
    out: GetBlacklistReportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlacklistReport") is not None:
        import capo_pinpoint_email.types.blacklist_report

        out["blacklist_report"] = (
            capo_pinpoint_email.types.blacklist_report._deserialize_json(
                data["BlacklistReport"]
            )
        )
    else:
        out["blacklist_report"] = {}
    return out
