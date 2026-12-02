"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_account
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.engagement_arn
    import capo_partnercentral_selling.types.engagement_contexts
    import capo_partnercentral_selling.types.engagement_description
    import capo_partnercentral_selling.types.engagement_identifier
    import capo_partnercentral_selling.types.engagement_title


class EngagementSearchSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_selling.types.engagement_identifier.EngagementIdentifier"
    ]
    """<p>The unique resource identifier of the engagement.</p>"""
    arn: NotRequired["capo_partnercentral_selling.types.engagement_arn.EngagementArn"]
    """<p>The Amazon Resource Name (ARN) of the engagement.</p>"""
    title: NotRequired[
        "capo_partnercentral_selling.types.engagement_title.EngagementTitle"
    ]
    """<p>The title of the engagement.</p>"""
    description: NotRequired[
        "capo_partnercentral_selling.types.engagement_description.EngagementDescription"
    ]
    """<p>A description of the engagement.</p>"""
    created_at: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The date and time when the engagement was created, in ISO 8601 format, in Coordinated Universal Time (UTC).</p>"""
    created_by: NotRequired["capo_partnercentral_selling.types.aws_account.AwsAccount"]
    """<p>The AWS account ID of the user who created the engagement.</p>"""
    member_count: NotRequired["int"]
    """<p>The number of members in the engagement.</p>"""
    modified_at: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The date and time when the engagement was last modified, in ISO 8601 format, in Coordinated Universal Time (UTC).</p>"""
    modified_by: NotRequired["capo_partnercentral_selling.types.aws_account.AwsAccount"]
    """<p>The AWS account ID of the user who last modified the engagement.</p>"""
    contexts: NotRequired[
        "capo_partnercentral_selling.types.engagement_contexts.EngagementContexts"
    ]
    """<p>The contexts associated with the engagement, such as prospecting results, lead details, and customer project details.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementSearchSummary) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "title" in value:
        out["Title"] = value["title"]
    if "description" in value:
        out["Description"] = value["description"]
    if "created_at" in value:
        import capo_partnercentral_selling.types.date_time

        out["CreatedAt"] = (
            capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
                value["created_at"]
            )
        )
    if "created_by" in value:
        out["CreatedBy"] = value["created_by"]
    if "member_count" in value:
        out["MemberCount"] = value["member_count"]
    if "modified_at" in value:
        import capo_partnercentral_selling.types.date_time

        out["ModifiedAt"] = (
            capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
                value["modified_at"]
            )
        )
    if "modified_by" in value:
        out["ModifiedBy"] = value["modified_by"]
    if "contexts" in value:
        import capo_partnercentral_selling.types.engagement_contexts

        out["Contexts"] = (
            capo_partnercentral_selling.types.engagement_contexts.serialize_aws_json_1_0(
                value["contexts"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> EngagementSearchSummary:
    out: EngagementSearchSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["created_at"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    if data.get("MemberCount") is not None:
        out["member_count"] = data["MemberCount"]
    if data.get("ModifiedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["modified_at"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["ModifiedAt"]
            )
        )
    if data.get("ModifiedBy") is not None:
        out["modified_by"] = data["ModifiedBy"]
    if data.get("Contexts") is not None:
        import capo_partnercentral_selling.types.engagement_contexts

        out["contexts"] = (
            capo_partnercentral_selling.types.engagement_contexts.deserialize_aws_json_1_0(
                data["Contexts"]
            )
        )
    return out


def redact_sensitive(value: EngagementSearchSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "created_by" in value:
        out["created_by"] = "*** Sensitive Data Redacted ***"
    if "modified_by" in value:
        out["modified_by"] = "*** Sensitive Data Redacted ***"
    if "contexts" in value:
        import capo_partnercentral_selling.types.engagement_contexts

        out["contexts"] = (
            capo_partnercentral_selling.types.engagement_contexts.redact_sensitive(
                value["contexts"]
            )
        )
    return out
