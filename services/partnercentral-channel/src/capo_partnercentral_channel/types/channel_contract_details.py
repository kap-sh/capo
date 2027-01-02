"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import DeserializationError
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
def _deserialize_aws_json_1_0(data: dict) -> ChannelContractDetails:
    if data.get("managedServicesAttestationDetails") is not None:
        import capo_partnercentral_channel.types.managed_services_attestation_details

        return {
            "managedServicesAttestationDetails": capo_partnercentral_channel.types.managed_services_attestation_details._deserialize_aws_json_1_0(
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


def _redact_sensitive(value: ChannelContractDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managedServicesAttestationDetails" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_details

        out["managedServicesAttestationDetails"] = (
            capo_partnercentral_channel.types.managed_services_attestation_details._redact_sensitive(
                value["managedServicesAttestationDetails"]
            )
        )
    return out
