"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ManagedServicesAttestationTypeFilters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list
    import capo_partnercentral_channel.types.relationship_identifier_filter_list


class ManagedServicesAttestationTypeFilters(TypedDict, closed=True):
    relationship_identifiers: NotRequired[
        "capo_partnercentral_channel.types.relationship_identifier_filter_list.RelationshipIdentifierFilterList"
    ]
    """<p>Filter by relationship identifiers.</p>"""
    legal_entity_names: NotRequired[
        "capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list.ChannelContractLegalEntityNameFilterList"
    ]
    """<p>Filter by legal entity names.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ManagedServicesAttestationTypeFilters) -> dict:
    out: dict = {}
    if "relationship_identifiers" in value:
        import capo_partnercentral_channel.types.relationship_identifier_filter_list

        out["relationshipIdentifiers"] = (
            capo_partnercentral_channel.types.relationship_identifier_filter_list.serialize_aws_json_1_0(
                value["relationship_identifiers"]
            )
        )
    if "legal_entity_names" in value:
        import capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list

        out["legalEntityNames"] = (
            capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list.serialize_aws_json_1_0(
                value["legal_entity_names"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ManagedServicesAttestationTypeFilters:
    out: ManagedServicesAttestationTypeFilters = {}  # type: ignore[typeddict-item]
    if data.get("relationshipIdentifiers") is not None:
        import capo_partnercentral_channel.types.relationship_identifier_filter_list

        out["relationship_identifiers"] = (
            capo_partnercentral_channel.types.relationship_identifier_filter_list.deserialize_aws_json_1_0(
                data["relationshipIdentifiers"]
            )
        )
    if data.get("legalEntityNames") is not None:
        import capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list

        out["legal_entity_names"] = (
            capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list.deserialize_aws_json_1_0(
                data["legalEntityNames"]
            )
        )
    return out


def redact_sensitive(value: ManagedServicesAttestationTypeFilters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "legal_entity_names" in value:
        import capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list

        out["legal_entity_names"] = (
            capo_partnercentral_channel.types.channel_contract_legal_entity_name_filter_list.redact_sensitive(
                value["legal_entity_names"]
            )
        )
    return out
