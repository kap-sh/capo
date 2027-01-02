"""Generated from Smithy shape ``com.amazonaws.bedrock#GetUseCaseForModelAccessResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.acknowledgement_form_data_body


class GetUseCaseForModelAccessResponse(TypedDict, closed=True):
    form_data: (
        "capo_bedrock.types.acknowledgement_form_data_body.AcknowledgementFormDataBody"
    )
    """<p>Get customer profile Response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUseCaseForModelAccessResponse:
    out: GetUseCaseForModelAccessResponse = {}  # type: ignore[typeddict-item]
    if data.get("formData") is not None:
        import capo_bedrock.types.acknowledgement_form_data_body

        out["form_data"] = (
            capo_bedrock.types.acknowledgement_form_data_body._deserialize_json(
                data["formData"]
            )
        )
    else:
        out["form_data"] = b""
    return out
