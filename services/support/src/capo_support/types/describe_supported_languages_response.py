"""Generated from Smithy shape ``com.amazonaws.support#DescribeSupportedLanguagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.supported_languages_list


class DescribeSupportedLanguagesResponse(TypedDict, closed=True):
    supported_languages: NotRequired[
        "capo_support.types.supported_languages_list.SupportedLanguagesList"
    ]
    """<p> A JSON-formatted array that contains the available ISO 639-1 language codes. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSupportedLanguagesResponse:
    out: DescribeSupportedLanguagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("supportedLanguages") is not None:
        import capo_support.types.supported_languages_list

        out["supported_languages"] = (
            capo_support.types.supported_languages_list._deserialize_aws_json_1_1(
                data["supportedLanguages"]
            )
        )
    return out
