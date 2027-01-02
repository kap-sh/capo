"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ProfileNextStepsHistories``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.profile_next_steps_history

ProfileNextStepsHistories: TypeAlias = list[
    "capo_partnercentral_selling.types.profile_next_steps_history.ProfileNextStepsHistory"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ProfileNextStepsHistories:
    import capo_partnercentral_selling.types.profile_next_steps_history

    out: ProfileNextStepsHistories = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.profile_next_steps_history._deserialize_aws_json_1_0(
                item
            )
        )
    return out
