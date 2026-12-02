"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListChannelContractsTypeSort``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import DeserializationError, SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.managed_services_attestation_type_sort


class ListChannelContractsTypeSortManagedServicesAttestationTypeSortMember(
    TypedDict, closed=True
):
    managedServicesAttestationTypeSort: "capo_partnercentral_channel.types.managed_services_attestation_type_sort.ManagedServicesAttestationTypeSort"


ListChannelContractsTypeSort: TypeAlias = (
    ListChannelContractsTypeSortManagedServicesAttestationTypeSortMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListChannelContractsTypeSort) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListChannelContractsTypeSort: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "managedServicesAttestationTypeSort" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_type_sort

        return {
            "managedServicesAttestationTypeSort": capo_partnercentral_channel.types.managed_services_attestation_type_sort.serialize_aws_json_1_0(
                value["managedServicesAttestationTypeSort"]
            )
        }
    else:
        raise SerializationError("ListChannelContractsTypeSort: no variant present")


def deserialize_aws_json_1_0(data: dict) -> ListChannelContractsTypeSort:
    if data.get("managedServicesAttestationTypeSort") is not None:
        import capo_partnercentral_channel.types.managed_services_attestation_type_sort

        return {
            "managedServicesAttestationTypeSort": capo_partnercentral_channel.types.managed_services_attestation_type_sort.deserialize_aws_json_1_0(
                data["managedServicesAttestationTypeSort"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ListChannelContractsTypeSort: no recognized variant key"
        )
