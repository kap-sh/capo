"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteAgenticPersonaConfigurationResult``."""

from typing_extensions import TypedDict


class DeleteAgenticPersonaConfigurationResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteAgenticPersonaConfigurationResult) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteAgenticPersonaConfigurationResult:
    out: DeleteAgenticPersonaConfigurationResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteAgenticPersonaConfigurationResult) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteAgenticPersonaConfigurationResult:
    out: DeleteAgenticPersonaConfigurationResult = {}  # type: ignore[typeddict-item]
    return out
