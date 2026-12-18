"""Generated from Smithy shape ``com.amazonaws.endusermessaging#DeleteAgreementAcceptanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.acceptance_id_or_arn


class DeleteAgreementAcceptanceInput(TypedDict, closed=True):
    acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn"
    """<p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAgreementAcceptanceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAgreementAcceptanceInput:
    out: DeleteAgreementAcceptanceInput = {}  # type: ignore[typeddict-item]
    if data.get("acceptanceId") is not None:
        out["acceptance_id"] = data["acceptanceId"]
    else:
        out["acceptance_id"] = ""
    return out
