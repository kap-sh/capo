"""Generated from Smithy shape ``com.amazonaws.devicefarm#ScheduleRunResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.run


class ScheduleRunResult(TypedDict, closed=True):
    run: NotRequired["capo_device_farm.types.run.Run"]
    """<p>Information about the scheduled run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ScheduleRunResult:
    out: ScheduleRunResult = {}  # type: ignore[typeddict-item]
    if data.get("run") is not None:
        import capo_device_farm.types.run

        out["run"] = capo_device_farm.types.run._deserialize_aws_json_1_1(data["run"])
    return out


def _redact_sensitive(value: ScheduleRunResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "run" in value:
        import capo_device_farm.types.run

        out["run"] = capo_device_farm.types.run._redact_sensitive(value["run"])
    return out
