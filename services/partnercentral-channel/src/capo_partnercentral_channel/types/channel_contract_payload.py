"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractPayload``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.managed_services_attestation_payload


class ChannelContractPayloadManagedServicesAttestationPayloadMember(
    TypedDict, closed=True
):
    managedServicesAttestationPayload: "capo_partnercentral_channel.types.managed_services_attestation_payload.ManagedServicesAttestationPayload"


ChannelContractPayload: TypeAlias = (
    ChannelContractPayloadManagedServicesAttestationPayloadMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ChannelContractPayload) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ChannelContractPayload: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "managedServicesAttestationPayload" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_payload

        return {
            "managedServicesAttestationPayload": capo_partnercentral_channel.types.managed_services_attestation_payload._serialize_aws_json_1_0(
                value["managedServicesAttestationPayload"]
            )
        }
    else:
        raise SerializationError("ChannelContractPayload: no variant present")


def _redact_sensitive(value: ChannelContractPayload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managedServicesAttestationPayload" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_payload

        out["managedServicesAttestationPayload"] = (
            capo_partnercentral_channel.types.managed_services_attestation_payload._redact_sensitive(
                value["managedServicesAttestationPayload"]
            )
        )
    return out
