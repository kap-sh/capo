"""Generated from Smithy shape ``com.amazonaws.forecast#TestWindowDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.test_window_summary

TestWindowDetails: TypeAlias = list[
    "capo_forecast.types.test_window_summary.TestWindowSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TestWindowDetails:
    import capo_forecast.types.test_window_summary

    out: TestWindowDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.test_window_summary._deserialize_aws_json_1_1(item)
        )
    return out
