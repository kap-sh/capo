"""Generated from Smithy shape ``com.amazonaws.endusermessaging#GetAgreementInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_name
    import capo_endusermessaging.types.agreement_version


class GetAgreementInput(TypedDict, closed=True):
    agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName"
    """<p>The name of the agreement.</p>"""
    agreement_version: NotRequired[
        "capo_endusermessaging.types.agreement_version.AgreementVersion"
    ]
    """<p>The version of the agreement. The default is the latest version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgreementInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAgreementInput:
    out: GetAgreementInput = {}  # type: ignore[typeddict-item]
    return out
