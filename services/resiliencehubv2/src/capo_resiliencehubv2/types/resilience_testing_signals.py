"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ResilienceTestingSignals``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_run_success_rate_signal


class ResilienceTestingSignals(TypedDict, closed=True):
    test_run_success_rate: NotRequired[
        "capo_resiliencehubv2.types.test_run_success_rate_signal.TestRunSuccessRateSignal"
    ]
    """<p>The settings of the test run success rate signal.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResilienceTestingSignals) -> dict:
    out: dict = {}
    if "test_run_success_rate" in value:
        import capo_resiliencehubv2.types.test_run_success_rate_signal

        out["testRunSuccessRate"] = (
            capo_resiliencehubv2.types.test_run_success_rate_signal._serialize_json(
                value["test_run_success_rate"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ResilienceTestingSignals:
    out: ResilienceTestingSignals = {}  # type: ignore[typeddict-item]
    if data.get("testRunSuccessRate") is not None:
        import capo_resiliencehubv2.types.test_run_success_rate_signal

        out["test_run_success_rate"] = (
            capo_resiliencehubv2.types.test_run_success_rate_signal._deserialize_json(
                data["testRunSuccessRate"]
            )
        )
    return out
