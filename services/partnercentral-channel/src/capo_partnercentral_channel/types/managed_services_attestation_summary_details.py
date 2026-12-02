"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ManagedServicesAttestationSummaryDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_contract_legal_entity_name
    import capo_partnercentral_channel.types.date_time
    import capo_partnercentral_channel.types.managed_services_supported_service_list
    import capo_partnercentral_channel.types.member_account_id_list
    import capo_partnercentral_channel.types.program_management_account_identifier
    import capo_partnercentral_channel.types.relationship_identifier


class ManagedServicesAttestationSummaryDetails(TypedDict, closed=True):
    legal_entity_name: "capo_partnercentral_channel.types.channel_contract_legal_entity_name.ChannelContractLegalEntityName"
    """<p>The legal name of the end customer's legal entity.</p>"""
    relationship_identifier: "capo_partnercentral_channel.types.relationship_identifier.RelationshipIdentifier"
    """<p>The identifier of the relationship covered by the attestation.</p>"""
    program_management_account_identifier: "capo_partnercentral_channel.types.program_management_account_identifier.ProgramManagementAccountIdentifier"
    """<p>The identifier of the program management account.</p>"""
    member_account_ids: NotRequired[
        "capo_partnercentral_channel.types.member_account_id_list.MemberAccountIdList"
    ]
    """<p>The AWS account IDs of the end customer's member accounts covered by the managed services.</p>"""
    end_date: "capo_partnercentral_channel.types.date_time.DateTime"
    """<p>The end date of the managed services attestation.</p>"""
    supported_services: "capo_partnercentral_channel.types.managed_services_supported_service_list.ManagedServicesSupportedServiceList"
    """<p>The managed services that the partner provides to the end customer.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ManagedServicesAttestationSummaryDetails) -> dict:
    out: dict = {}
    out["legalEntityName"] = value["legal_entity_name"]
    out["relationshipIdentifier"] = value["relationship_identifier"]
    out["programManagementAccountIdentifier"] = value[
        "program_management_account_identifier"
    ]
    if "member_account_ids" in value:
        import capo_partnercentral_channel.types.member_account_id_list

        out["memberAccountIds"] = (
            capo_partnercentral_channel.types.member_account_id_list.serialize_aws_json_1_0(
                value["member_account_ids"]
            )
        )
    import capo_partnercentral_channel.types.date_time

    out["endDate"] = capo_partnercentral_channel.types.date_time.serialize_aws_json_1_0(
        value["end_date"]
    )
    import capo_partnercentral_channel.types.managed_services_supported_service_list

    out["supportedServices"] = (
        capo_partnercentral_channel.types.managed_services_supported_service_list.serialize_aws_json_1_0(
            value["supported_services"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ManagedServicesAttestationSummaryDetails:
    out: ManagedServicesAttestationSummaryDetails = {}  # type: ignore[typeddict-item]
    if data.get("legalEntityName") is not None:
        out["legal_entity_name"] = data["legalEntityName"]
    else:
        out["legal_entity_name"] = ""
    if data.get("relationshipIdentifier") is not None:
        out["relationship_identifier"] = data["relationshipIdentifier"]
    else:
        out["relationship_identifier"] = ""
    if data.get("programManagementAccountIdentifier") is not None:
        out["program_management_account_identifier"] = data[
            "programManagementAccountIdentifier"
        ]
    else:
        out["program_management_account_identifier"] = ""
    if data.get("memberAccountIds") is not None:
        import capo_partnercentral_channel.types.member_account_id_list

        out["member_account_ids"] = (
            capo_partnercentral_channel.types.member_account_id_list.deserialize_aws_json_1_0(
                data["memberAccountIds"]
            )
        )
    if data.get("endDate") is not None:
        import capo_partnercentral_channel.types.date_time

        out["end_date"] = (
            capo_partnercentral_channel.types.date_time.deserialize_aws_json_1_0(
                data["endDate"]
            )
        )
    else:
        import datetime

        out["end_date"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("supportedServices") is not None:
        import capo_partnercentral_channel.types.managed_services_supported_service_list

        out["supported_services"] = (
            capo_partnercentral_channel.types.managed_services_supported_service_list.deserialize_aws_json_1_0(
                data["supportedServices"]
            )
        )
    else:
        out["supported_services"] = []
    return out


def redact_sensitive(value: ManagedServicesAttestationSummaryDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "legal_entity_name" in value:
        out["legal_entity_name"] = "*** Sensitive Data Redacted ***"
    return out
