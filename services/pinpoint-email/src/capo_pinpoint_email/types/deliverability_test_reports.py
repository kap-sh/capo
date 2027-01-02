"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DeliverabilityTestReports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.deliverability_test_report

DeliverabilityTestReports: TypeAlias = list[
    "capo_pinpoint_email.types.deliverability_test_report.DeliverabilityTestReport"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeliverabilityTestReports:
    import capo_pinpoint_email.types.deliverability_test_report

    out: DeliverabilityTestReports = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_email.types.deliverability_test_report._deserialize_json(item)
        )
    return out
