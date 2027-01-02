"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CustomTarget``."""

from typing_extensions import NotRequired, TypedDict


class CustomTarget(TypedDict, closed=True):
    version: NotRequired["str"]
    """A label for the version that was tried, for example "sonnet-5.5 + prompt-v3"."""
    endpoint: NotRequired["str"]
    """A free-form description of where or how the custom target was invoked, for example a URL or a prompt name."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomTarget) -> dict:
    out: dict = {}
    if "version" in value:
        out["version"] = value["version"]
    if "endpoint" in value:
        out["endpoint"] = value["endpoint"]
    return out


def _deserialize_cbor(data: dict) -> CustomTarget:
    out: CustomTarget = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    return out
