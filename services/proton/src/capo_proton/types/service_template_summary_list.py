"""Generated from Smithy shape ``com.amazonaws.proton#ServiceTemplateSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.service_template_summary

ServiceTemplateSummaryList: TypeAlias = list[
    "capo_proton.types.service_template_summary.ServiceTemplateSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ServiceTemplateSummaryList:
    import capo_proton.types.service_template_summary

    out: ServiceTemplateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_proton.types.service_template_summary._deserialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: ServiceTemplateSummaryList) -> list[Any]:
    import capo_proton.types.service_template_summary

    return [
        capo_proton.types.service_template_summary._redact_sensitive(item)
        for item in value
    ]
