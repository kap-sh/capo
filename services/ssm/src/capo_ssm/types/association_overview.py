"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationOverview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.association_status_aggregated_count
    import capo_ssm.types.status_name


class AssociationOverview(TypedDict, closed=True):
    status: NotRequired["capo_ssm.types.status_name.StatusName"]
    """<p>The status of the association. Status can be: Pending, Success, or Failed.</p>"""
    detailed_status: NotRequired["capo_ssm.types.status_name.StatusName"]
    """<p>A detailed status of the association.</p>"""
    association_status_aggregated_count: NotRequired[
        "capo_ssm.types.association_status_aggregated_count.AssociationStatusAggregatedCount"
    ]
    """<p>Returns the number of targets for the association status. For example, if you created an association with two managed nodes, and one of them was successful, this would return the count of managed nodes by status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociationOverview:
    out: AssociationOverview = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("DetailedStatus") is not None:
        out["detailed_status"] = data["DetailedStatus"]
    if data.get("AssociationStatusAggregatedCount") is not None:
        import capo_ssm.types.association_status_aggregated_count

        out["association_status_aggregated_count"] = (
            capo_ssm.types.association_status_aggregated_count._deserialize_aws_json_1_1(
                data["AssociationStatusAggregatedCount"]
            )
        )
    return out
