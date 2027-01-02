"""Generated from Smithy shape ``com.amazonaws.xray#SamplingStatisticsDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_xray.types.borrow_count
    import capo_xray.types.client_id
    import capo_xray.types.request_count
    import capo_xray.types.rule_name
    import capo_xray.types.sampled_count
    import capo_xray.types.timestamp


class SamplingStatisticsDocument(TypedDict, closed=True):
    rule_name: "capo_xray.types.rule_name.RuleName"
    """<p>The name of the sampling rule.</p>"""
    client_id: "capo_xray.types.client_id.ClientID"
    """<p>A unique identifier for the service in hexadecimal.</p>"""
    timestamp: "capo_xray.types.timestamp.Timestamp"
    """<p>The current time.</p>"""
    request_count: "capo_xray.types.request_count.RequestCount"
    """<p>The number of requests that matched the rule.</p>"""
    sampled_count: "capo_xray.types.sampled_count.SampledCount"
    """<p>The number of requests recorded.</p>"""
    borrow_count: "capo_xray.types.borrow_count.BorrowCount"
    """<p>The number of requests recorded with borrowed reservoir quota.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SamplingStatisticsDocument) -> dict:
    out: dict = {}
    out["RuleName"] = value["rule_name"]
    out["ClientID"] = value["client_id"]
    import capo_xray.types.timestamp

    out["Timestamp"] = capo_xray.types.timestamp._serialize_json(value["timestamp"])
    out["RequestCount"] = value.get("request_count", 0)
    out["SampledCount"] = value.get("sampled_count", 0)
    out["BorrowCount"] = value.get("borrow_count", 0)
    return out
