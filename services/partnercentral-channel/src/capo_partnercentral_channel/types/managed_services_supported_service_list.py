"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ManagedServicesSupportedServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.managed_services_supported_service

ManagedServicesSupportedServiceList: TypeAlias = list[
    "capo_partnercentral_channel.types.managed_services_supported_service.ManagedServicesSupportedService"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ManagedServicesSupportedServiceList) -> list:
    import capo_partnercentral_channel.types.managed_services_supported_service

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_channel.types.managed_services_supported_service._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> ManagedServicesSupportedServiceList:
    import capo_partnercentral_channel.types.managed_services_supported_service

    out: ManagedServicesSupportedServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_channel.types.managed_services_supported_service._deserialize_aws_json_1_0(
                item
            )
        )
    return out
