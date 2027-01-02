"""Generated from Smithy shape ``com.amazonaws.ecs#AutoRepairConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.auto_repair_actions_status


class AutoRepairConfiguration(TypedDict, closed=True):
    actions_status: NotRequired[
        "capo_ecs.types.auto_repair_actions_status.AutoRepairActionsStatus"
    ]
    """<p>The status of auto repair actions for the capacity provider. When set to <code>ENABLED</code>, Amazon ECS automatically replaces container instances with an <code>IMPAIRED</code> health status. When set to <code>DISABLED</code>, Amazon ECS still monitors container instance health but does not automatically replace impaired instances.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoRepairConfiguration) -> dict:
    out: dict = {}
    if "actions_status" in value:
        import capo_ecs.types.auto_repair_actions_status

        out["actionsStatus"] = (
            capo_ecs.types.auto_repair_actions_status._serialize_aws_json_1_1(
                value["actions_status"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AutoRepairConfiguration:
    out: AutoRepairConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("actionsStatus") is not None:
        import capo_ecs.types.auto_repair_actions_status

        out["actions_status"] = (
            capo_ecs.types.auto_repair_actions_status._deserialize_aws_json_1_1(
                data["actionsStatus"]
            )
        )
    return out
