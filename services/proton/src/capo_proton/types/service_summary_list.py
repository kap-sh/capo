"""Generated from Smithy shape ``com.amazonaws.proton#ServiceSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.service_summary

ServiceSummaryList: TypeAlias = list["capo_proton.types.service_summary.ServiceSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ServiceSummaryList:
    import capo_proton.types.service_summary

    out: ServiceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_proton.types.service_summary._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: ServiceSummaryList) -> list[Any]:
    import capo_proton.types.service_summary

    return [capo_proton.types.service_summary._redact_sensitive(item) for item in value]
