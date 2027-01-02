"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#FilterLifeCycleStage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.stage

FilterLifeCycleStage: TypeAlias = list["capo_partnercentral_selling.types.stage.Stage"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterLifeCycleStage) -> list:
    import capo_partnercentral_selling.types.stage

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.stage._serialize_aws_json_1_0(item)
        )
    return out
