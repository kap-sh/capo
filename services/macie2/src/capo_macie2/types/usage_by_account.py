"""Generated from Smithy shape ``com.amazonaws.macie2#UsageByAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.currency
    import capo_macie2.types.service_limit
    import capo_macie2.types.usage_type


class UsageByAccount(TypedDict, closed=True):
    currency: NotRequired["capo_macie2.types.currency.Currency"]
    """<p>The type of currency that the value for the metric (estimatedCost) is reported in.</p>"""
    estimated_cost: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The estimated value for the metric.</p>"""
    service_limit: NotRequired["capo_macie2.types.service_limit.ServiceLimit"]
    """<p>The current value for the quota that corresponds to the metric specified by the type field.</p>"""
    type: NotRequired["capo_macie2.types.usage_type.UsageType"]
    """<p>The name of the metric. Possible values are: AUTOMATED_OBJECT_MONITORING, to monitor S3 objects for automated sensitive data discovery; AUTOMATED_SENSITIVE_DATA_DISCOVERY, to analyze S3 objects for automated sensitive data discovery; DATA_INVENTORY_EVALUATION, to monitor S3 buckets; and, SENSITIVE_DATA_DISCOVERY, to run classification jobs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageByAccount:
    out: UsageByAccount = {}  # type: ignore[typeddict-item]
    if data.get("currency") is not None:
        import capo_macie2.types.currency

        out["currency"] = capo_macie2.types.currency._deserialize_json(data["currency"])
    if data.get("estimatedCost") is not None:
        out["estimated_cost"] = data["estimatedCost"]
    if data.get("serviceLimit") is not None:
        import capo_macie2.types.service_limit

        out["service_limit"] = capo_macie2.types.service_limit._deserialize_json(
            data["serviceLimit"]
        )
    if data.get("type") is not None:
        import capo_macie2.types.usage_type

        out["type"] = capo_macie2.types.usage_type._deserialize_json(data["type"])
    return out
