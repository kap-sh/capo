"""Generated from Smithy shape ``com.amazonaws.bedrock#DeleteGuardrailRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_identifier
    import capo_bedrock.types.guardrail_numerical_version


class DeleteGuardrailRequest(TypedDict, closed=True):
    guardrail_identifier: "capo_bedrock.types.guardrail_identifier.GuardrailIdentifier"
    """<p>The unique identifier of the guardrail. This can be an ID or the ARN.</p>"""
    guardrail_version: NotRequired[
        "capo_bedrock.types.guardrail_numerical_version.GuardrailNumericalVersion"
    ]
    """<p>The version of the guardrail.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteGuardrailRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteGuardrailRequest:
    out: DeleteGuardrailRequest = {}  # type: ignore[typeddict-item]
    if data.get("guardrailIdentifier") is not None:
        out["guardrail_identifier"] = data["guardrailIdentifier"]
    else:
        out["guardrail_identifier"] = ""
    if data.get("guardrailVersion") is not None:
        out["guardrail_version"] = data["guardrailVersion"]
    return out
