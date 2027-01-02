"""Generated from Smithy shape ``com.amazonaws.fsx#AdministrativeActionFailureDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.error_message


class AdministrativeActionFailureDetails(TypedDict, closed=True):
    message: NotRequired["capo_fsx.types.error_message.ErrorMessage"]
    """<p>Error message providing details about the failed administrative action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdministrativeActionFailureDetails:
    out: AdministrativeActionFailureDetails = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
