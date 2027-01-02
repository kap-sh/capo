"""Generated from Smithy shape ``com.amazonaws.codebuild#DeleteSourceCredentialsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class DeleteSourceCredentialsInput(TypedDict, closed=True):
    arn: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p> The Amazon Resource Name (ARN) of the token.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSourceCredentialsInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteSourceCredentialsInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
