"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CreateRelationshipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id
    import capo_partnercentral_channel.types.account_scope
    import capo_partnercentral_channel.types.association_type
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.client_token
    import capo_partnercentral_channel.types.date_time
    import capo_partnercentral_channel.types.program_management_account_identifier
    import capo_partnercentral_channel.types.relationship_display_name
    import capo_partnercentral_channel.types.resale_account_model
    import capo_partnercentral_channel.types.sector
    import capo_partnercentral_channel.types.support_plan
    import capo_partnercentral_channel.types.tag_list


class CreateRelationshipRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier for the relationship.</p>"""
    association_type: (
        "capo_partnercentral_channel.types.association_type.AssociationType"
    )
    """<p>The type of association for the relationship (e.g., reseller, distributor).</p>"""
    program_management_account_identifier: "capo_partnercentral_channel.types.program_management_account_identifier.ProgramManagementAccountIdentifier"
    """<p>The identifier of the program management account for this relationship.</p>"""
    associated_account_id: NotRequired[
        "capo_partnercentral_channel.types.account_id.AccountId"
    ]
    """<p>The AWS account ID to associate in this relationship.</p>"""
    display_name: "capo_partnercentral_channel.types.relationship_display_name.RelationshipDisplayName"
    """<p>A human-readable name for the relationship.</p>"""
    resale_account_model: NotRequired[
        "capo_partnercentral_channel.types.resale_account_model.ResaleAccountModel"
    ]
    """<p>The resale account model for the relationship. Applies only to billing transfer relationships.</p>"""
    sector: "capo_partnercentral_channel.types.sector.Sector"
    """<p>The business sector for the relationship.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_channel.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>"""
    tags: NotRequired["capo_partnercentral_channel.types.tag_list.TagList"]
    """<p>Key-value pairs to associate with the relationship.</p>"""
    requested_support_plan: NotRequired[
        "capo_partnercentral_channel.types.support_plan.SupportPlan"
    ]
    """<p>The support plan requested for this relationship. Applies only to billing transfer relationships.</p>"""
    account_scope: NotRequired[
        "capo_partnercentral_channel.types.account_scope.AccountScope"
    ]
    """<p>The account scope for a managed services relationship (for example, entire organization, specific member accounts). Applies only to managed services relationships.</p>"""
    start_date: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The start date of the managed services relationship. Applies only to managed services relationships.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateRelationshipRequest) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    import capo_partnercentral_channel.types.association_type

    out["associationType"] = (
        capo_partnercentral_channel.types.association_type._serialize_aws_json_1_0(
            value["association_type"]
        )
    )
    out["programManagementAccountIdentifier"] = value[
        "program_management_account_identifier"
    ]
    if "associated_account_id" in value:
        out["associatedAccountId"] = value["associated_account_id"]
    out["displayName"] = value["display_name"]
    if "resale_account_model" in value:
        import capo_partnercentral_channel.types.resale_account_model

        out["resaleAccountModel"] = (
            capo_partnercentral_channel.types.resale_account_model._serialize_aws_json_1_0(
                value["resale_account_model"]
            )
        )
    import capo_partnercentral_channel.types.sector

    out["sector"] = capo_partnercentral_channel.types.sector._serialize_aws_json_1_0(
        value["sector"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_partnercentral_channel.types.tag_list

        out["tags"] = (
            capo_partnercentral_channel.types.tag_list._serialize_aws_json_1_0(
                value["tags"]
            )
        )
    if "requested_support_plan" in value:
        import capo_partnercentral_channel.types.support_plan

        out["requestedSupportPlan"] = (
            capo_partnercentral_channel.types.support_plan._serialize_aws_json_1_0(
                value["requested_support_plan"]
            )
        )
    if "account_scope" in value:
        import capo_partnercentral_channel.types.account_scope

        out["accountScope"] = (
            capo_partnercentral_channel.types.account_scope._serialize_aws_json_1_0(
                value["account_scope"]
            )
        )
    if "start_date" in value:
        import capo_partnercentral_channel.types.date_time

        out["startDate"] = (
            capo_partnercentral_channel.types.date_time._serialize_aws_json_1_0(
                value["start_date"]
            )
        )
    return out
