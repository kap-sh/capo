"""Generated from Smithy shape ``com.amazonaws.sustainability#GranularityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sustainability.types.month


class GranularityConfiguration(TypedDict, closed=True):
    fiscal_year_start_month: "capo_sustainability.types.month.Month"
    """<p> The month (1-12) when the fiscal year begins. Used for <code>YEARLY_FISCAL</code> and <code>QUARTERLY_FISCAL</code> granularity. Defaults to 1 (January). </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GranularityConfiguration) -> dict:
    out: dict = {}
    out["FiscalYearStartMonth"] = value.get("fiscal_year_start_month", 1)
    return out
