"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ScheduledActionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.scheduled_action_association

ScheduledActionsList: TypeAlias = list[
    "capo_redshift_serverless.types.scheduled_action_association.ScheduledActionAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ScheduledActionsList:
    import capo_redshift_serverless.types.scheduled_action_association

    out: ScheduledActionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.scheduled_action_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out
