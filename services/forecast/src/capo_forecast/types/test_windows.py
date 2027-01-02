"""Generated from Smithy shape ``com.amazonaws.forecast#TestWindows``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.window_summary

TestWindows: TypeAlias = list["capo_forecast.types.window_summary.WindowSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TestWindows:
    import capo_forecast.types.window_summary

    out: TestWindows = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecast.types.window_summary._deserialize_aws_json_1_1(item))
    return out
