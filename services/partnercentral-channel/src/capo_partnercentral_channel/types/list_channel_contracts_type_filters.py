"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListChannelContractsTypeFilters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import DeserializationError, SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.managed_services_attestation_type_filters


class ListChannelContractsTypeFiltersManagedServicesAttestationTypeFiltersMember(
    TypedDict, closed=True
):
    managedServicesAttestationTypeFilters: "capo_partnercentral_channel.types.managed_services_attestation_type_filters.ManagedServicesAttestationTypeFilters"


ListChannelContractsTypeFilters: TypeAlias = (
    ListChannelContractsTypeFiltersManagedServicesAttestationTypeFiltersMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListChannelContractsTypeFilters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListChannelContractsTypeFilters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "managedServicesAttestationTypeFilters" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_type_filters

        return {
            "managedServicesAttestationTypeFilters": capo_partnercentral_channel.types.managed_services_attestation_type_filters.serialize_aws_json_1_0(
                value["managedServicesAttestationTypeFilters"]
            )
        }
    else:
        raise SerializationError("ListChannelContractsTypeFilters: no variant present")


def deserialize_aws_json_1_0(data: dict) -> ListChannelContractsTypeFilters:
    if data.get("managedServicesAttestationTypeFilters") is not None:
        import capo_partnercentral_channel.types.managed_services_attestation_type_filters

        return {
            "managedServicesAttestationTypeFilters": capo_partnercentral_channel.types.managed_services_attestation_type_filters.deserialize_aws_json_1_0(
                data["managedServicesAttestationTypeFilters"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ListChannelContractsTypeFilters: no recognized variant key"
        )


def redact_sensitive(value: ListChannelContractsTypeFilters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managedServicesAttestationTypeFilters" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_type_filters

        out["managedServicesAttestationTypeFilters"] = (
            capo_partnercentral_channel.types.managed_services_attestation_type_filters.redact_sensitive(
                value["managedServicesAttestationTypeFilters"]
            )
        )
    return out
