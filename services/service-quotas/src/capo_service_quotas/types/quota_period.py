"""Generated from Smithy shape ``com.amazonaws.servicequotas#QuotaPeriod``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.period_unit
    import capo_service_quotas.types.period_value


class QuotaPeriod(TypedDict, closed=True):
    period_value: NotRequired["capo_service_quotas.types.period_value.PeriodValue"]
    """<p>The value associated with the reported <code>PeriodUnit</code>.</p>"""
    period_unit: NotRequired["capo_service_quotas.types.period_unit.PeriodUnit"]
    """<p>The time unit.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QuotaPeriod:
    out: QuotaPeriod = {}  # type: ignore[typeddict-item]
    if data.get("PeriodValue") is not None:
        out["period_value"] = data["PeriodValue"]
    if data.get("PeriodUnit") is not None:
        import capo_service_quotas.types.period_unit

        out["period_unit"] = (
            capo_service_quotas.types.period_unit._deserialize_aws_json_1_1(
                data["PeriodUnit"]
            )
        )
    return out
