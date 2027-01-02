"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementGroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.engagement_group_arn
    import capo_partnercentral_selling.types.engagement_group_description
    import capo_partnercentral_selling.types.engagement_group_name
    import capo_partnercentral_selling.types.group_id
    import capo_partnercentral_selling.types.readiness_level


class EngagementGroupSummary(TypedDict, closed=True):
    id: "capo_partnercentral_selling.types.group_id.GroupId"
    """<p>The unique identifier of the engagement group. Pass this value to <code>SearchEngagements</code> as <code>GroupId</code>.</p>"""
    arn: NotRequired[
        "capo_partnercentral_selling.types.engagement_group_arn.EngagementGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the engagement group.</p>"""
    catalog: NotRequired[
        "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    ]
    """<p>The catalog that the engagement group belongs to.</p>"""
    name: NotRequired[
        "capo_partnercentral_selling.types.engagement_group_name.EngagementGroupName"
    ]
    """<p>The name of the engagement group.</p>"""
    description: NotRequired[
        "capo_partnercentral_selling.types.engagement_group_description.EngagementGroupDescription"
    ]
    """<p>A description of the engagements that the group targets.</p>"""
    count: NotRequired["int"]
    """<p>The number of engagements in the group that are available to you.</p>"""
    readiness_level: NotRequired[
        "capo_partnercentral_selling.types.readiness_level.ReadinessLevel"
    ]
    """<p>The readiness level of the engagement group, which indicates the recommended call to action for its leads.</p>"""
    updated_at: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The date and time when the engagement group was last updated, in ISO 8601 format, in Coordinated Universal Time (UTC).</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EngagementGroupSummary:
    out: EngagementGroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    if data.get("ReadinessLevel") is not None:
        import capo_partnercentral_selling.types.readiness_level

        out["readiness_level"] = (
            capo_partnercentral_selling.types.readiness_level._deserialize_aws_json_1_0(
                data["ReadinessLevel"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["updated_at"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["UpdatedAt"]
            )
        )
    return out
