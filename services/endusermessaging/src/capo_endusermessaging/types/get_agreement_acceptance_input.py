"""Generated from Smithy shape ``com.amazonaws.endusermessaging#GetAgreementAcceptanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.acceptance_id_or_arn


class GetAgreementAcceptanceInput(TypedDict, closed=True):
    acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn"
    """<p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>"""
    include_agreement: NotRequired["bool"]
    """<p>Specifies whether to include the agreement, with a presigned URL for its document, in the response. The default is false.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgreementAcceptanceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAgreementAcceptanceInput:
    out: GetAgreementAcceptanceInput = {}  # type: ignore[typeddict-item]
    if data.get("acceptanceId") is not None:
        out["acceptance_id"] = data["acceptanceId"]
    else:
        out["acceptance_id"] = ""
    if data.get("includeAgreement") is not None:
        out["include_agreement"] = data["includeAgreement"]
    return out
