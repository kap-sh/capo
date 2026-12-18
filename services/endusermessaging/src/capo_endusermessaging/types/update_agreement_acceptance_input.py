"""Generated from Smithy shape ``com.amazonaws.endusermessaging#UpdateAgreementAcceptanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.acceptance_id_or_arn
    import capo_endusermessaging.types.acceptance_status
    import capo_endusermessaging.types.agreement_version


class UpdateAgreementAcceptanceInput(TypedDict, closed=True):
    acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn"
    """<p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>"""
    acceptance_status: NotRequired[
        "capo_endusermessaging.types.acceptance_status.AcceptanceStatus"
    ]
    """<p>The new status of the agreement acceptance: WITHDRAWN or ACCEPTED. You can't specify REVOKED, because only AWS revokes agreement acceptances. To change the status from WITHDRAWN to ACCEPTED, you must also specify acceptedAgreementVersion.</p>"""
    accepted_agreement_version: NotRequired[
        "capo_endusermessaging.types.agreement_version.AgreementVersion"
    ]
    """<p>The version of the agreement to accept. It must be the latest version of the agreement. Don't specify it together with an acceptanceStatus of WITHDRAWN.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAgreementAcceptanceInput) -> dict:
    out: dict = {}
    if "acceptance_status" in value:
        import capo_endusermessaging.types.acceptance_status

        out["acceptanceStatus"] = (
            capo_endusermessaging.types.acceptance_status.serialize_json(
                value["acceptance_status"]
            )
        )
    if "accepted_agreement_version" in value:
        out["acceptedAgreementVersion"] = value["accepted_agreement_version"]
    return out


def deserialize_json(data: dict) -> UpdateAgreementAcceptanceInput:
    out: UpdateAgreementAcceptanceInput = {}  # type: ignore[typeddict-item]
    if data.get("acceptanceId") is not None:
        out["acceptance_id"] = data["acceptanceId"]
    else:
        out["acceptance_id"] = ""
    if data.get("acceptanceStatus") is not None:
        import capo_endusermessaging.types.acceptance_status

        out["acceptance_status"] = (
            capo_endusermessaging.types.acceptance_status.deserialize_json(
                data["acceptanceStatus"]
            )
        )
    if data.get("acceptedAgreementVersion") is not None:
        out["accepted_agreement_version"] = data["acceptedAgreementVersion"]
    return out
