"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#InvitationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.invitation_status

InvitationStatusList: TypeAlias = list[
    "capo_partnercentral_selling.types.invitation_status.InvitationStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InvitationStatusList) -> list:
    import capo_partnercentral_selling.types.invitation_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.invitation_status._serialize_aws_json_1_0(
                item
            )
        )
    return out
