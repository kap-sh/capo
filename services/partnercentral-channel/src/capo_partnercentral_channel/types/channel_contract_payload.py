"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractPayload``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import DeserializationError, SerializationError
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
def serialize_aws_json_1_0(value: ChannelContractPayload) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ChannelContractPayload: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "managedServicesAttestationPayload" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_payload

        return {
            "managedServicesAttestationPayload": capo_partnercentral_channel.types.managed_services_attestation_payload.serialize_aws_json_1_0(
                value["managedServicesAttestationPayload"]
            )
        }
    else:
        raise SerializationError("ChannelContractPayload: no variant present")


def deserialize_aws_json_1_0(data: dict) -> ChannelContractPayload:
    if data.get("managedServicesAttestationPayload") is not None:
        import capo_partnercentral_channel.types.managed_services_attestation_payload

        return {
            "managedServicesAttestationPayload": capo_partnercentral_channel.types.managed_services_attestation_payload.deserialize_aws_json_1_0(
                data["managedServicesAttestationPayload"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ChannelContractPayload: no recognized variant key")


def redact_sensitive(value: ChannelContractPayload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managedServicesAttestationPayload" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_payload

        out["managedServicesAttestationPayload"] = (
            capo_partnercentral_channel.types.managed_services_attestation_payload.redact_sensitive(
                value["managedServicesAttestationPayload"]
            )
        )
    return out
