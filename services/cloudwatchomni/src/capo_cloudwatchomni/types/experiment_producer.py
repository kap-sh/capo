"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentProducer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.producer_kind


class ExperimentProducer(TypedDict, closed=True):
    kind: "capo_cloudwatchomni.types.producer_kind.ProducerKind"
    """The kind of producer."""
    name: "str"
    """The name of the producer, from 1 to 128 characters."""
    version: NotRequired["str"]
    """The version of the producer, from 1 to 64 characters."""
    external_id: NotRequired["str"]
    """The ID of the job in the producing system, such as a CI run ID."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentProducer) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.producer_kind

    out["kind"] = capo_cloudwatchomni.types.producer_kind._serialize_cbor(value["kind"])
    out["name"] = value["name"]
    if "version" in value:
        out["version"] = value["version"]
    if "external_id" in value:
        out["externalId"] = value["external_id"]
    return out


def _deserialize_cbor(data: dict) -> ExperimentProducer:
    out: ExperimentProducer = {}  # type: ignore[typeddict-item]
    if data.get("kind") is not None:
        import capo_cloudwatchomni.types.producer_kind

        out["kind"] = capo_cloudwatchomni.types.producer_kind._deserialize_cbor(
            data["kind"]
        )
    else:
        import typing

        out["kind"] = typing.cast(
            "capo_cloudwatchomni.types.producer_kind.ProducerKind", ""
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("externalId") is not None:
        out["external_id"] = data["externalId"]
    return out
