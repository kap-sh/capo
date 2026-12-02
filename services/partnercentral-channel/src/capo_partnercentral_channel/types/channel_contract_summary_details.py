"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractSummaryDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import DeserializationError, SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.managed_services_attestation_summary_details


class ChannelContractSummaryDetailsManagedServicesAttestationDetailsMember(
    TypedDict, closed=True
):
    managedServicesAttestationDetails: "capo_partnercentral_channel.types.managed_services_attestation_summary_details.ManagedServicesAttestationSummaryDetails"


ChannelContractSummaryDetails: TypeAlias = (
    ChannelContractSummaryDetailsManagedServicesAttestationDetailsMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ChannelContractSummaryDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ChannelContractSummaryDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "managedServicesAttestationDetails" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_summary_details

        return {
            "managedServicesAttestationDetails": capo_partnercentral_channel.types.managed_services_attestation_summary_details.serialize_aws_json_1_0(
                value["managedServicesAttestationDetails"]
            )
        }
    else:
        raise SerializationError("ChannelContractSummaryDetails: no variant present")


def deserialize_aws_json_1_0(data: dict) -> ChannelContractSummaryDetails:
    if data.get("managedServicesAttestationDetails") is not None:
        import capo_partnercentral_channel.types.managed_services_attestation_summary_details

        return {
            "managedServicesAttestationDetails": capo_partnercentral_channel.types.managed_services_attestation_summary_details.deserialize_aws_json_1_0(
                data["managedServicesAttestationDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ChannelContractSummaryDetails: no recognized variant key"
        )


def redact_sensitive(value: ChannelContractSummaryDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managedServicesAttestationDetails" in value:
        import capo_partnercentral_channel.types.managed_services_attestation_summary_details

        out["managedServicesAttestationDetails"] = (
            capo_partnercentral_channel.types.managed_services_attestation_summary_details.redact_sensitive(
                value["managedServicesAttestationDetails"]
            )
        )
    return out
