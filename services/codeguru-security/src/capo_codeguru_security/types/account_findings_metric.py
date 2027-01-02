"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#AccountFindingsMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_codeguru_security.types.finding_metrics_value_per_severity


class AccountFindingsMetric(TypedDict, closed=True):
    date: NotRequired["datetime.datetime"]
    """<p>The date from which the findings metrics were retrieved.</p>"""
    new_findings: NotRequired[
        "capo_codeguru_security.types.finding_metrics_value_per_severity.FindingMetricsValuePerSeverity"
    ]
    """<p>The number of new findings of each severity on the specified date.</p>"""
    closed_findings: NotRequired[
        "capo_codeguru_security.types.finding_metrics_value_per_severity.FindingMetricsValuePerSeverity"
    ]
    """<p>The number of closed findings of each severity on the specified date.</p>"""
    open_findings: NotRequired[
        "capo_codeguru_security.types.finding_metrics_value_per_severity.FindingMetricsValuePerSeverity"
    ]
    """<p>The number of open findings of each severity as of the specified date.</p>"""
    mean_time_to_close: NotRequired[
        "capo_codeguru_security.types.finding_metrics_value_per_severity.FindingMetricsValuePerSeverity"
    ]
    """<p>The average time in days it takes to close findings of each severity as of a specified date.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountFindingsMetric:
    out: AccountFindingsMetric = {}  # type: ignore[typeddict-item]
    if data.get("date") is not None:
        import capo_codeguru_security.types._prelude.timestamp

        out["date"] = capo_codeguru_security.types._prelude.timestamp._deserialize_json(
            data["date"]
        )
    if data.get("newFindings") is not None:
        import capo_codeguru_security.types.finding_metrics_value_per_severity

        out["new_findings"] = (
            capo_codeguru_security.types.finding_metrics_value_per_severity._deserialize_json(
                data["newFindings"]
            )
        )
    if data.get("closedFindings") is not None:
        import capo_codeguru_security.types.finding_metrics_value_per_severity

        out["closed_findings"] = (
            capo_codeguru_security.types.finding_metrics_value_per_severity._deserialize_json(
                data["closedFindings"]
            )
        )
    if data.get("openFindings") is not None:
        import capo_codeguru_security.types.finding_metrics_value_per_severity

        out["open_findings"] = (
            capo_codeguru_security.types.finding_metrics_value_per_severity._deserialize_json(
                data["openFindings"]
            )
        )
    if data.get("meanTimeToClose") is not None:
        import capo_codeguru_security.types.finding_metrics_value_per_severity

        out["mean_time_to_close"] = (
            capo_codeguru_security.types.finding_metrics_value_per_severity._deserialize_json(
                data["meanTimeToClose"]
            )
        )
    return out
