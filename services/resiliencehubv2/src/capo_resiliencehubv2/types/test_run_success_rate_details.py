"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestRunSuccessRateDetails``."""

from typing_extensions import NotRequired, TypedDict


class TestRunSuccessRateDetails(TypedDict, closed=True):
    total_test_run_count: NotRequired["int"]
    """<p>The number of recommended test templates whose latest run passed or failed.</p>"""
    passed_test_run_count: NotRequired["int"]
    """<p>The number of recommended test templates whose latest run passed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestRunSuccessRateDetails:
    out: TestRunSuccessRateDetails = {}  # type: ignore[typeddict-item]
    if data.get("totalTestRunCount") is not None:
        out["total_test_run_count"] = data["totalTestRunCount"]
    if data.get("passedTestRunCount") is not None:
        out["passed_test_run_count"] = data["passedTestRunCount"]
    return out
