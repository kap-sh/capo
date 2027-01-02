"""Generated from Smithy shape ``com.amazonaws.sagemaker#SubscribedWorkteams``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.subscribed_workteam

SubscribedWorkteams: TypeAlias = list[
    "capo_sagemaker.types.subscribed_workteam.SubscribedWorkteam"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubscribedWorkteams:
    import capo_sagemaker.types.subscribed_workteam

    out: SubscribedWorkteams = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.subscribed_workteam._deserialize_aws_json_1_1(item)
        )
    return out
