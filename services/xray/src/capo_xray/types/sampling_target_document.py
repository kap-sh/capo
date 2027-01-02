"""Generated from Smithy shape ``com.amazonaws.xray#SamplingTargetDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.double
    import capo_xray.types.nullable_integer
    import capo_xray.types.sampling_boost
    import capo_xray.types.string
    import capo_xray.types.timestamp


class SamplingTargetDocument(TypedDict, closed=True):
    rule_name: NotRequired["capo_xray.types.string.String"]
    """<p>The name of the sampling rule.</p>"""
    fixed_rate: "capo_xray.types.double.Double"
    """<p>The percentage of matching requests to instrument, after the reservoir is exhausted.</p>"""
    reservoir_quota: NotRequired["capo_xray.types.nullable_integer.NullableInteger"]
    """<p>The number of requests per second that X-Ray allocated for this service.</p>"""
    reservoir_quota_ttl: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>When the reservoir quota expires.</p>"""
    interval: NotRequired["capo_xray.types.nullable_integer.NullableInteger"]
    """<p>The number of seconds for the service to wait before getting sampling targets again.</p>"""
    sampling_boost: NotRequired["capo_xray.types.sampling_boost.SamplingBoost"]
    """<p>The sampling boost that X-Ray allocated for this service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SamplingTargetDocument:
    out: SamplingTargetDocument = {}  # type: ignore[typeddict-item]
    if data.get("RuleName") is not None:
        out["rule_name"] = data["RuleName"]
    if data.get("FixedRate") is not None:
        out["fixed_rate"] = float(data["FixedRate"])
    else:
        out["fixed_rate"] = 0
    if data.get("ReservoirQuota") is not None:
        out["reservoir_quota"] = data["ReservoirQuota"]
    if data.get("ReservoirQuotaTTL") is not None:
        import capo_xray.types.timestamp

        out["reservoir_quota_ttl"] = capo_xray.types.timestamp._deserialize_json(
            data["ReservoirQuotaTTL"]
        )
    if data.get("Interval") is not None:
        out["interval"] = data["Interval"]
    if data.get("SamplingBoost") is not None:
        import capo_xray.types.sampling_boost

        out["sampling_boost"] = capo_xray.types.sampling_boost._deserialize_json(
            data["SamplingBoost"]
        )
    return out
