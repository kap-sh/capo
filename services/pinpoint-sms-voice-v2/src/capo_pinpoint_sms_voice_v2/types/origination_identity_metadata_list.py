"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#OriginationIdentityMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.origination_identity_metadata

OriginationIdentityMetadataList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.origination_identity_metadata.OriginationIdentityMetadata"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OriginationIdentityMetadataList:
    import capo_pinpoint_sms_voice_v2.types.origination_identity_metadata

    out: OriginationIdentityMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.origination_identity_metadata._deserialize_aws_json_1_0(
                item
            )
        )
    return out
