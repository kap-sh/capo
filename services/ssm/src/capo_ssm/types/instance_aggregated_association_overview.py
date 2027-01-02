"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceAggregatedAssociationOverview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.instance_association_status_aggregated_count
    import capo_ssm.types.status_name


class InstanceAggregatedAssociationOverview(TypedDict, closed=True):
    detailed_status: NotRequired["capo_ssm.types.status_name.StatusName"]
    """<p>Detailed status information about the aggregated associations.</p>"""
    instance_association_status_aggregated_count: NotRequired[
        "capo_ssm.types.instance_association_status_aggregated_count.InstanceAssociationStatusAggregatedCount"
    ]
    """<p>The number of associations for the managed nodes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceAggregatedAssociationOverview:
    out: InstanceAggregatedAssociationOverview = {}  # type: ignore[typeddict-item]
    if data.get("DetailedStatus") is not None:
        out["detailed_status"] = data["DetailedStatus"]
    if data.get("InstanceAssociationStatusAggregatedCount") is not None:
        import capo_ssm.types.instance_association_status_aggregated_count

        out["instance_association_status_aggregated_count"] = (
            capo_ssm.types.instance_association_status_aggregated_count._deserialize_aws_json_1_1(
                data["InstanceAssociationStatusAggregatedCount"]
            )
        )
    return out
