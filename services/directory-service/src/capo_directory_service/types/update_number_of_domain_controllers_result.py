"""Generated from Smithy shape ``com.amazonaws.directoryservice#UpdateNumberOfDomainControllersResult``."""

from typing_extensions import TypedDict


class UpdateNumberOfDomainControllersResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateNumberOfDomainControllersResult:
    out: UpdateNumberOfDomainControllersResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateNumberOfDomainControllersResult:
    out: UpdateNumberOfDomainControllersResult = {}  # type: ignore[typeddict-item]
    return out
