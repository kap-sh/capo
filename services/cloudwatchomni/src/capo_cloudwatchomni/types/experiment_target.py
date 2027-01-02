"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.target_definition


class ExperimentTarget(TypedDict, closed=True):
    name: NotRequired["str"]
    """A display name for the target."""
    service_name: "str"
    """The service.name of the target's spans. Copied, with environment, into every case and run record. Control characters, apostrophes and backslashes are not allowed, because this value and environment are matched against span attributes and interpolated into telemetry query filters."""
    environment: "str"
    """The environment the target runs in, for example beta or prod. Copied, with serviceName, into every case and run record."""
    definition: "capo_cloudwatchomni.types.target_definition.TargetDefinition"
    """The kind of target and its identity. Cannot be changed after the experiment is created."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentTarget) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    out["serviceName"] = value["service_name"]
    out["environment"] = value["environment"]
    import capo_cloudwatchomni.types.target_definition

    out["definition"] = capo_cloudwatchomni.types.target_definition._serialize_cbor(
        value["definition"]
    )
    return out


def _deserialize_cbor(data: dict) -> ExperimentTarget:
    out: ExperimentTarget = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    else:
        out["service_name"] = ""
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    else:
        out["environment"] = ""
    if data.get("definition") is not None:
        import capo_cloudwatchomni.types.target_definition

        out["definition"] = (
            capo_cloudwatchomni.types.target_definition._deserialize_cbor(
                data["definition"]
            )
        )
    else:
        out["definition"] = {"$unknown": {"name": ""}}
    return out
