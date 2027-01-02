"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetSandboxesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.sandbox_ids
    import capo_codebuild.types.sandboxes


class BatchGetSandboxesOutput(TypedDict, closed=True):
    sandboxes: NotRequired["capo_codebuild.types.sandboxes.Sandboxes"]
    """<p>Information about the requested sandboxes.</p>"""
    sandboxes_not_found: NotRequired["capo_codebuild.types.sandbox_ids.SandboxIds"]
    """<p>The IDs of sandboxes for which information could not be found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetSandboxesOutput:
    out: BatchGetSandboxesOutput = {}  # type: ignore[typeddict-item]
    if data.get("sandboxes") is not None:
        import capo_codebuild.types.sandboxes

        out["sandboxes"] = capo_codebuild.types.sandboxes._deserialize_aws_json_1_1(
            data["sandboxes"]
        )
    if data.get("sandboxesNotFound") is not None:
        import capo_codebuild.types.sandbox_ids

        out["sandboxes_not_found"] = (
            capo_codebuild.types.sandbox_ids._deserialize_aws_json_1_1(
                data["sandboxesNotFound"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchGetSandboxesOutput:
    out: BatchGetSandboxesOutput = {}  # type: ignore[typeddict-item]
    if data.get("sandboxes") is not None:
        import capo_codebuild.types.sandboxes

        out["sandboxes"] = capo_codebuild.types.sandboxes._deserialize_cbor(
            data["sandboxes"]
        )
    if data.get("sandboxesNotFound") is not None:
        import capo_codebuild.types.sandbox_ids

        out["sandboxes_not_found"] = capo_codebuild.types.sandbox_ids._deserialize_cbor(
            data["sandboxesNotFound"]
        )
    return out
