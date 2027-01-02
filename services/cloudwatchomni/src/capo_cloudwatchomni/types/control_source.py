"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ControlSource``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_run_id
    import capo_cloudwatchomni.types.latest_passed_filter
    import capo_cloudwatchomni.types.target_config


class ControlSourceTargetMember(TypedDict, closed=True):
    target: "capo_cloudwatchomni.types.target_config.TargetConfig"


class ControlSourceRunIdMember(TypedDict, closed=True):
    runId: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"


class ControlSourceLatestPassedMember(TypedDict, closed=True):
    latestPassed: "capo_cloudwatchomni.types.latest_passed_filter.LatestPassedFilter"


ControlSource: TypeAlias = (
    ControlSourceTargetMember
    | ControlSourceRunIdMember
    | ControlSourceLatestPassedMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ControlSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ControlSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "target" in value:
        import capo_cloudwatchomni.types.target_config

        return {
            "target": capo_cloudwatchomni.types.target_config._serialize_cbor(
                value["target"]
            )
        }
    elif "runId" in value:
        return {"runId": value["runId"]}
    elif "latestPassed" in value:
        import capo_cloudwatchomni.types.latest_passed_filter

        return {
            "latestPassed": capo_cloudwatchomni.types.latest_passed_filter._serialize_cbor(
                value["latestPassed"]
            )
        }
    else:
        raise SerializationError("ControlSource: no variant present")


def _deserialize_cbor(data: dict) -> ControlSource:
    if data.get("target") is not None:
        import capo_cloudwatchomni.types.target_config

        return {
            "target": capo_cloudwatchomni.types.target_config._deserialize_cbor(
                data["target"]
            )
        }
    elif data.get("runId") is not None:
        return {"runId": data["runId"]}
    elif data.get("latestPassed") is not None:
        import capo_cloudwatchomni.types.latest_passed_filter

        return {
            "latestPassed": capo_cloudwatchomni.types.latest_passed_filter._deserialize_cbor(
                data["latestPassed"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ControlSource: no recognized variant key")


def _redact_sensitive(value: ControlSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target" in value:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config._redact_sensitive(
            value["target"]
        )
    return out
