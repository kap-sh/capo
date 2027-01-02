"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ResourceSnapshotSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.resource_snapshot_summary

ResourceSnapshotSummaryList: TypeAlias = list[
    "capo_partnercentral_selling.types.resource_snapshot_summary.ResourceSnapshotSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResourceSnapshotSummaryList:
    import capo_partnercentral_selling.types.resource_snapshot_summary

    out: ResourceSnapshotSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.resource_snapshot_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: ResourceSnapshotSummaryList) -> list[Any]:
    import capo_partnercentral_selling.types.resource_snapshot_summary

    return [
        capo_partnercentral_selling.types.resource_snapshot_summary._redact_sensitive(
            item
        )
        for item in value
    ]
