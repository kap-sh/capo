"""Generated from Smithy shape ``com.amazonaws.coda#DelegationSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.delegation_summary

DelegationSummaryList: TypeAlias = list[
    "capo_coda.types.delegation_summary.DelegationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DelegationSummaryList:
    import capo_coda.types.delegation_summary

    out: DelegationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.delegation_summary._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: DelegationSummaryList) -> list[Any]:
    import capo_coda.types.delegation_summary

    return [
        capo_coda.types.delegation_summary._redact_sensitive(item) for item in value
    ]
