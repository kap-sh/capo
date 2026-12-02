"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeployStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.deployment_step_status


class DeployStep(TypedDict, closed=True):
    status: "capo_amplifygen3.types.deployment_step_status.DeploymentStepStatus"
    """<p>The status of the step.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The time at which the step started.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The time at which the step ended.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeployStep) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.deployment_step_status

    out["Status"] = capo_amplifygen3.types.deployment_step_status.serialize_json(
        value["status"]
    )
    if "started_at" in value:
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


def deserialize_json(data: dict) -> DeployStep:
    out: DeployStep = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.deployment_step_status

        out["status"] = capo_amplifygen3.types.deployment_step_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.deployment_step_status.DeploymentStepStatus", ""
        )
    if data.get("StartedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["started_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["ended_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["EndedAt"]
        )
    return out
