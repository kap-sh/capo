"""Generated from Smithy shape ``com.amazonaws.codebuild#DeleteFleetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class DeleteFleetInput(TypedDict, closed=True):
    arn: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p>The ARN of the compute fleet.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFleetInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteFleetInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
