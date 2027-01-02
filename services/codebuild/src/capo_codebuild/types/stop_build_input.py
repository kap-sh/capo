"""Generated from Smithy shape ``com.amazonaws.codebuild#StopBuildInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class StopBuildInput(TypedDict, closed=True):
    id: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p>The ID of the build.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopBuildInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopBuildInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out
