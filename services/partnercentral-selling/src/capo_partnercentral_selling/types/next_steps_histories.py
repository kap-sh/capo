"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#NextStepsHistories``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.next_steps_history

NextStepsHistories: TypeAlias = list[
    "capo_partnercentral_selling.types.next_steps_history.NextStepsHistory"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NextStepsHistories) -> list:
    import capo_partnercentral_selling.types.next_steps_history

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.next_steps_history._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> NextStepsHistories:
    import capo_partnercentral_selling.types.next_steps_history

    out: NextStepsHistories = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.next_steps_history._deserialize_aws_json_1_0(
                item
            )
        )
    return out
