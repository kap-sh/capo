"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteTagsResult``."""

from typing_extensions import TypedDict


class DeleteTagsResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteTagsResult:
    out: DeleteTagsResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteTagsResult:
    out: DeleteTagsResult = {}  # type: ignore[typeddict-item]
    return out
