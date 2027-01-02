"""Generated from Smithy shape ``com.amazonaws.codebuild#DeleteProjectInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class DeleteProjectInput(TypedDict, closed=True):
    name: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p>The name of the build project.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteProjectInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteProjectInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
