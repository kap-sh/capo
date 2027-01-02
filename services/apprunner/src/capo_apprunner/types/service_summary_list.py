"""Generated from Smithy shape ``com.amazonaws.apprunner#ServiceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.service_summary

ServiceSummaryList: TypeAlias = list[
    "capo_apprunner.types.service_summary.ServiceSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ServiceSummaryList:
    import capo_apprunner.types.service_summary

    out: ServiceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apprunner.types.service_summary._deserialize_aws_json_1_0(item))
    return out
