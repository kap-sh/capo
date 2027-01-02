"""Generated from Smithy shape ``com.amazonaws.route53domains#UpdateTagsForDomainResponse``."""

from typing_extensions import TypedDict


class UpdateTagsForDomainResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateTagsForDomainResponse:
    out: UpdateTagsForDomainResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateTagsForDomainResponse:
    out: UpdateTagsForDomainResponse = {}  # type: ignore[typeddict-item]
    return out
