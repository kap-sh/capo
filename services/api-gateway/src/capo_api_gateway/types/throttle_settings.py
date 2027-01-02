"""Generated from Smithy shape ``com.amazonaws.apigateway#ThrottleSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.double
    import capo_api_gateway.types.integer


class ThrottleSettings(TypedDict, closed=True):
    burst_limit: "capo_api_gateway.types.integer.Integer"
    """<p>The API target request burst rate limit. This allows more requests through for a period of time than the target rate limit.</p>"""
    rate_limit: "capo_api_gateway.types.double.Double"
    """<p>The API target request rate limit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ThrottleSettings) -> dict:
    out: dict = {}
    out["burstLimit"] = value.get("burst_limit", 0)
    out["rateLimit"] = (
        "NaN"
        if value.get("rate_limit", 0) != value.get("rate_limit", 0)
        else "Infinity"
        if value.get("rate_limit", 0) == float("inf")
        else "-Infinity"
        if value.get("rate_limit", 0) == float("-inf")
        else value.get("rate_limit", 0)
    )
    return out


def _deserialize_json(data: dict) -> ThrottleSettings:
    out: ThrottleSettings = {}  # type: ignore[typeddict-item]
    if data.get("burstLimit") is not None:
        out["burst_limit"] = data["burstLimit"]
    else:
        out["burst_limit"] = 0
    if data.get("rateLimit") is not None:
        out["rate_limit"] = float(data["rateLimit"])
    else:
        out["rate_limit"] = 0
    return out
