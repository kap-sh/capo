"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormLanguageConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_language_code


class EvaluationFormLanguageConfiguration(TypedDict, closed=True):
    form_language: NotRequired[
        "capo_connect.types.evaluation_form_language_code.EvaluationFormLanguageCode"
    ]
    """<p>The language for the evaluation form.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormLanguageConfiguration) -> dict:
    out: dict = {}
    if "form_language" in value:
        import capo_connect.types.evaluation_form_language_code

        out["FormLanguage"] = (
            capo_connect.types.evaluation_form_language_code._serialize_json(
                value["form_language"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EvaluationFormLanguageConfiguration:
    out: EvaluationFormLanguageConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("FormLanguage") is not None:
        import capo_connect.types.evaluation_form_language_code

        out["form_language"] = (
            capo_connect.types.evaluation_form_language_code._deserialize_json(
                data["FormLanguage"]
            )
        )
    return out
