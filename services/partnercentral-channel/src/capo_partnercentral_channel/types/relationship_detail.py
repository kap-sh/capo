"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#RelationshipDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id
    import capo_partnercentral_channel.types.account_scope
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.association_type
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_contract_id
    import capo_partnercentral_channel.types.date_time
    import capo_partnercentral_channel.types.program_management_account_id
    import capo_partnercentral_channel.types.relationship_display_name
    import capo_partnercentral_channel.types.relationship_id
    import capo_partnercentral_channel.types.resale_account_model
    import capo_partnercentral_channel.types.revision
    import capo_partnercentral_channel.types.sector


class RelationshipDetail(TypedDict, closed=True):
    arn: NotRequired["capo_partnercentral_channel.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the relationship.</p>"""
    id: NotRequired["capo_partnercentral_channel.types.relationship_id.RelationshipId"]
    """<p>The unique identifier of the relationship.</p>"""
    revision: NotRequired["capo_partnercentral_channel.types.revision.Revision"]
    """<p>The current revision number of the relationship.</p>"""
    catalog: NotRequired["capo_partnercentral_channel.types.catalog.Catalog"]
    """<p>The catalog identifier associated with the relationship.</p>"""
    association_type: NotRequired[
        "capo_partnercentral_channel.types.association_type.AssociationType"
    ]
    """<p>The type of association for the relationship.</p>"""
    program_management_account_id: NotRequired[
        "capo_partnercentral_channel.types.program_management_account_id.ProgramManagementAccountId"
    ]
    """<p>The identifier of the program management account.</p>"""
    associated_account_id: NotRequired[
        "capo_partnercentral_channel.types.account_id.AccountId"
    ]
    """<p>The AWS account ID associated in this relationship.</p>"""
    display_name: NotRequired[
        "capo_partnercentral_channel.types.relationship_display_name.RelationshipDisplayName"
    ]
    """<p>The display name of the relationship.</p>"""
    resale_account_model: NotRequired[
        "capo_partnercentral_channel.types.resale_account_model.ResaleAccountModel"
    ]
    """<p>The resale account model for the relationship. Applies only to billing transfer relationships.</p>"""
    sector: NotRequired["capo_partnercentral_channel.types.sector.Sector"]
    """<p>The business sector for the relationship.</p>"""
    account_scope: NotRequired[
        "capo_partnercentral_channel.types.account_scope.AccountScope"
    ]
    """<p>The account scope of the managed services relationship. Applies only to managed services relationships.</p>"""
    channel_contract_id: NotRequired[
        "capo_partnercentral_channel.types.channel_contract_id.ChannelContractId"
    ]
    """<p>The identifier of the channel contract currently in effect for the relationship. Applies only to managed services relationships.</p>"""
    created_at: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The timestamp when the relationship was created.</p>"""
    updated_at: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The timestamp when the relationship was last updated.</p>"""
    start_date: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The start date of the relationship.</p>"""
    end_date: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The end date of the relationship.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RelationshipDetail:
    out: RelationshipDetail = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    if data.get("associationType") is not None:
        import capo_partnercentral_channel.types.association_type

        out["association_type"] = (
            capo_partnercentral_channel.types.association_type._deserialize_aws_json_1_0(
                data["associationType"]
            )
        )
    if data.get("programManagementAccountId") is not None:
        out["program_management_account_id"] = data["programManagementAccountId"]
    if data.get("associatedAccountId") is not None:
        out["associated_account_id"] = data["associatedAccountId"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("resaleAccountModel") is not None:
        import capo_partnercentral_channel.types.resale_account_model

        out["resale_account_model"] = (
            capo_partnercentral_channel.types.resale_account_model._deserialize_aws_json_1_0(
                data["resaleAccountModel"]
            )
        )
    if data.get("sector") is not None:
        import capo_partnercentral_channel.types.sector

        out["sector"] = (
            capo_partnercentral_channel.types.sector._deserialize_aws_json_1_0(
                data["sector"]
            )
        )
    if data.get("accountScope") is not None:
        import capo_partnercentral_channel.types.account_scope

        out["account_scope"] = (
            capo_partnercentral_channel.types.account_scope._deserialize_aws_json_1_0(
                data["accountScope"]
            )
        )
    if data.get("channelContractId") is not None:
        out["channel_contract_id"] = data["channelContractId"]
    if data.get("createdAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["created_at"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["updated_at"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["updatedAt"]
            )
        )
    if data.get("startDate") is not None:
        import capo_partnercentral_channel.types.date_time

        out["start_date"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["startDate"]
            )
        )
    if data.get("endDate") is not None:
        import capo_partnercentral_channel.types.date_time

        out["end_date"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["endDate"]
            )
        )
    return out
