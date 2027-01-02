"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ServicePeriodTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.service_period_type

ServicePeriodTypeList: TypeAlias = list[
    "capo_partnercentral_channel.types.service_period_type.ServicePeriodType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ServicePeriodTypeList) -> list:
    import capo_partnercentral_channel.types.service_period_type

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_channel.types.service_period_type._serialize_aws_json_1_0(
                item
            )
        )
    return out
