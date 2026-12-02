"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import DeserializationError, SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.managed_services_attestation_details


class ChannelContractDetailsManagedServicesAttestationDetailsMember(
    TypedDict, closed=True
):
    managedServicesAttestationDetails: "capo_partnercentral_channel.types.managed_services_attestation_details.ManagedServicesAttestationDetails"


ChannelContractDetails: TypeAlias = (
    ChannelContractDetailsManagedServicesAttestationDetailsMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ChannelContractDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ChannelContractDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "managedServicesAttestationDetails" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_details

        return {
            "managedServicesAttestationDetails": capo_partnercentral_channel.types.managed_services_attestation_details.serialize_aws_json_1_0(
                value["managedServicesAttestationDetails"]
            )
        }
    else:
        raise SerializationError("ChannelContractDetails: no variant present")


def deserialize_aws_json_1_0(data: dict) -> ChannelContractDetails:
    if data.get("managedServicesAttestationDetails") is not None:
        import capo_partnercentral_channel.types.managed_services_attestation_details

        return {
            "managedServicesAttestationDetails": capo_partnercentral_channel.types.managed_services_attestation_details.deserialize_aws_json_1_0(
                data["managedServicesAttestationDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ChannelContractDetails: no recognized variant key")


def redact_sensitive(value: ChannelContractDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managedServicesAttestationDetails" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_details

        out["managedServicesAttestationDetails"] = (
            capo_partnercentral_channel.types.managed_services_attestation_details.redact_sensitive(
                value["managedServicesAttestationDetails"]
            )
        )
    return out
