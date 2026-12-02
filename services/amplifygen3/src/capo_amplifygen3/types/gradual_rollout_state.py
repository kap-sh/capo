"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GradualRolloutState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.gradual_rollout_status
    import capo_amplifygen3.types.rollout_stage_list
    import capo_amplifygen3.types.routing_config


class GradualRolloutState(TypedDict, closed=True):
    status: "capo_amplifygen3.types.gradual_rollout_status.GradualRolloutStatus"
    """<p>The status of the resource.</p>"""
    source_routing_config: "capo_amplifygen3.types.routing_config.RoutingConfig"
    """<p>The traffic routing at the start of the gradual rollout.</p>"""
    target_routing_config: "capo_amplifygen3.types.routing_config.RoutingConfig"
    """<p>The traffic routing at the end of the gradual rollout.</p>"""
    schedule: "capo_amplifygen3.types.rollout_stage_list.RolloutStageList"
    """<p>The stages of the gradual rollout.</p>"""
    current_stage_index: "int"
    """<p>The index of the current gradual rollout stage.</p>"""
    started_at: "datetime.datetime"
    """<p>The time at which processing started. The value is in ISO-8601 format.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The time at which processing ended. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GradualRolloutState) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.gradual_rollout_status

    out["Status"] = capo_amplifygen3.types.gradual_rollout_status.serialize_json(
        value["status"]
    )
    import capo_amplifygen3.types.routing_config

    out["SourceRoutingConfig"] = capo_amplifygen3.types.routing_config.serialize_json(
        value["source_routing_config"]
    )
    import capo_amplifygen3.types.routing_config

    out["TargetRoutingConfig"] = capo_amplifygen3.types.routing_config.serialize_json(
        value["target_routing_config"]
    )
    import capo_amplifygen3.types.rollout_stage_list

    out["Schedule"] = capo_amplifygen3.types.rollout_stage_list.serialize_json(
        value["schedule"]
    )
    out["CurrentStageIndex"] = value["current_stage_index"]
    import capo_amplifygen3.types._prelude.timestamp

    out["StartedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["started_at"]
    )
    if "ended_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["EndedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["ended_at"]
        )
    return out


def deserialize_json(data: dict) -> GradualRolloutState:
    out: GradualRolloutState = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.gradual_rollout_status

        out["status"] = capo_amplifygen3.types.gradual_rollout_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.gradual_rollout_status.GradualRolloutStatus", ""
        )
    if data.get("SourceRoutingConfig") is not None:
        import capo_amplifygen3.types.routing_config

        out["source_routing_config"] = (
            capo_amplifygen3.types.routing_config.deserialize_json(
                data["SourceRoutingConfig"]
            )
        )
    else:
        out["source_routing_config"] = []
    if data.get("TargetRoutingConfig") is not None:
        import capo_amplifygen3.types.routing_config

        out["target_routing_config"] = (
            capo_amplifygen3.types.routing_config.deserialize_json(
                data["TargetRoutingConfig"]
            )
        )
    else:
        out["target_routing_config"] = []
    if data.get("Schedule") is not None:
        import capo_amplifygen3.types.rollout_stage_list

        out["schedule"] = capo_amplifygen3.types.rollout_stage_list.deserialize_json(
            data["Schedule"]
        )
    else:
        out["schedule"] = []
    if data.get("CurrentStageIndex") is not None:
        out["current_stage_index"] = data["CurrentStageIndex"]
    else:
        out["current_stage_index"] = 0
    if data.get("StartedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["started_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["StartedAt"]
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("EndedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["ended_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["EndedAt"]
        )
    return out
