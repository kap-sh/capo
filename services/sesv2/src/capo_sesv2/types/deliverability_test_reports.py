"""Generated from Smithy shape ``com.amazonaws.sesv2#DeliverabilityTestReports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.deliverability_test_report

DeliverabilityTestReports: TypeAlias = list[
    "capo_sesv2.types.deliverability_test_report.DeliverabilityTestReport"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DeliverabilityTestReports:
    import capo_sesv2.types.deliverability_test_report

    out: DeliverabilityTestReports = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.deliverability_test_report.deserialize_json(item))
    return out
