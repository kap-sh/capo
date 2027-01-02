"""Generated from Smithy shape ``com.amazonaws.codebuild#StopSandboxInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class StopSandboxInput(TypedDict, closed=True):
    id: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p>Information about the requested sandbox ID.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopSandboxInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopSandboxInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out
