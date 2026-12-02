"""Generated from Smithy shape ``com.amazonaws.fsx#OntapError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.error_code
    import capo_fsx.types.error_message


class OntapError(TypedDict, closed=True):
    message: NotRequired["capo_fsx.types.error_message.ErrorMessage"]
    """<p>The error message returned by ONTAP.</p>"""
    code: NotRequired["capo_fsx.types.error_code.ErrorCode"]
    """<p>The error code returned by ONTAP.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: OntapError) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    if "code" in value:
        out["Code"] = value["code"]
    return out


def deserialize_aws_json_1_1(data: dict) -> OntapError:
    out: OntapError = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    return out
