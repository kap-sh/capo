"""Generated from Smithy shape ``com.amazonaws.securityir#GetFindingMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_security_ir.types.membership_id


class GetFindingMetricsRequest(TypedDict, closed=True):
    membership_id: "capo_security_ir.types.membership_id.MembershipId"
    """<p>The unique identifier of the membership to retrieve finding-lifecycle metrics for.</p>"""
    start_date: "datetime.datetime"
    """<p>The start of the date range to retrieve metrics for. This value is the beginning of a day-aligned UTC window and is inclusive.</p>"""
    end_date: "datetime.datetime"
    """<p>The end of the date range to retrieve metrics for. This value is the end of a day-aligned UTC window and is inclusive.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetFindingMetricsRequest) -> dict:
    out: dict = {}
    return out
