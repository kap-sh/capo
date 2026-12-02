"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloErrorBudget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_budget_unit


class SloErrorBudget(TypedDict, closed=True):
    unit: "capo_cloudwatchomni.types.slo_budget_unit.SloBudgetUnit"
    """Whether the budget is counted in events or in periods."""
    total: NotRequired["float"]
    """The budget allowed in the window so far."""
    consumed: NotRequired["float"]
    """The budget spent in the window so far."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloErrorBudget) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.slo_budget_unit

    out["unit"] = capo_cloudwatchomni.types.slo_budget_unit.serialize_cbor(
        value["unit"]
    )
    if "total" in value:
        out["total"] = value["total"]
    if "consumed" in value:
        out["consumed"] = value["consumed"]
    return out


def deserialize_cbor(data: dict) -> SloErrorBudget:
    out: SloErrorBudget = {}  # type: ignore[typeddict-item]
    if data.get("unit") is not None:
        import capo_cloudwatchomni.types.slo_budget_unit

        out["unit"] = capo_cloudwatchomni.types.slo_budget_unit.deserialize_cbor(
            data["unit"]
        )
    else:
        import typing

        out["unit"] = typing.cast(
            "capo_cloudwatchomni.types.slo_budget_unit.SloBudgetUnit", ""
        )
    if data.get("total") is not None:
        out["total"] = float(data["total"])
    if data.get("consumed") is not None:
        out["consumed"] = float(data["consumed"])
    return out
