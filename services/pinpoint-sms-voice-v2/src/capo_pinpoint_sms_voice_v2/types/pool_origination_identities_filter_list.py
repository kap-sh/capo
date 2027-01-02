"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#PoolOriginationIdentitiesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.pool_origination_identities_filter

PoolOriginationIdentitiesFilterList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.pool_origination_identities_filter.PoolOriginationIdentitiesFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PoolOriginationIdentitiesFilterList) -> list:
    import capo_pinpoint_sms_voice_v2.types.pool_origination_identities_filter

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.pool_origination_identities_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
