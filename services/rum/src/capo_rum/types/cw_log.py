"""Generated from Smithy shape ``com.amazonaws.rum#CwLog``."""

from typing_extensions import NotRequired, TypedDict


class CwLog(TypedDict, closed=True):
    cw_log_enabled: NotRequired["bool"]
    """<p>Indicated whether the app monitor stores copies of the data that RUM collects in CloudWatch Logs.</p>"""
    cw_log_group: NotRequired["str"]
    """<p>The name of the log group where the copies are stored.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CwLog:
    out: CwLog = {}  # type: ignore[typeddict-item]
    if data.get("CwLogEnabled") is not None:
        out["cw_log_enabled"] = data["CwLogEnabled"]
    if data.get("CwLogGroup") is not None:
        out["cw_log_group"] = data["CwLogGroup"]
    return out
