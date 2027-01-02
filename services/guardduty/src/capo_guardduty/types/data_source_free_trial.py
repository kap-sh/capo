"""Generated from Smithy shape ``com.amazonaws.guardduty#DataSourceFreeTrial``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer


class DataSourceFreeTrial(TypedDict, closed=True):
    free_trial_days_remaining: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>A value that specifies the number of days left to use each enabled data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceFreeTrial:
    out: DataSourceFreeTrial = {}  # type: ignore[typeddict-item]
    if data.get("freeTrialDaysRemaining") is not None:
        out["free_trial_days_remaining"] = data["freeTrialDaysRemaining"]
    return out
