"""Generated from Smithy shape ``com.amazonaws.endusermessaging#GetAgreementOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_endusermessaging.errors import DeserializationError

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement


class GetAgreementOutput(TypedDict, closed=True):
    agreement: "capo_endusermessaging.types.agreement.Agreement"
    """<p>The agreement.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgreementOutput) -> dict:
    out: dict = {}
    import capo_endusermessaging.types.agreement

    out["agreement"] = capo_endusermessaging.types.agreement.serialize_json(
        value["agreement"]
    )
    return out


def deserialize_json(data: dict) -> GetAgreementOutput:
    out: GetAgreementOutput = {}  # type: ignore[typeddict-item]
    if data.get("agreement") is not None:
        import capo_endusermessaging.types.agreement

        out["agreement"] = capo_endusermessaging.types.agreement.deserialize_json(
            data["agreement"]
        )
    else:
        raise DeserializationError("GetAgreementOutput.agreement required")
    return out


def redact_sensitive(value: GetAgreementOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agreement" in value:
        import capo_endusermessaging.types.agreement

        out["agreement"] = capo_endusermessaging.types.agreement.redact_sensitive(
            value["agreement"]
        )
    return out
