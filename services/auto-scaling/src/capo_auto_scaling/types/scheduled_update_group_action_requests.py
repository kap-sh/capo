"""Generated from Smithy shape ``com.amazonaws.autoscaling#ScheduledUpdateGroupActionRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling.types.scheduled_update_group_action_request

ScheduledUpdateGroupActionRequests: TypeAlias = list[
    "capo_auto_scaling.types.scheduled_update_group_action_request.ScheduledUpdateGroupActionRequest"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ScheduledUpdateGroupActionRequests, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.scheduled_update_group_action_request

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.scheduled_update_group_action_request._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ScheduledUpdateGroupActionRequests, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.scheduled_update_group_action_request

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.scheduled_update_group_action_request._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
