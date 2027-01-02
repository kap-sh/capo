"""Generated from Smithy shape ``com.amazonaws.support#DescribeCreateCaseOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.communication_type_options_list
    import capo_support.types.validated_language_availability


class DescribeCreateCaseOptionsResponse(TypedDict, closed=True):
    language_availability: NotRequired[
        "capo_support.types.validated_language_availability.ValidatedLanguageAvailability"
    ]
    """<p>Language availability can be any of the following:</p> <ul> <li> <p> available </p> </li> <li> <p> best_effort </p> </li> <li> <p> unavailable </p> </li> </ul>"""
    communication_types: NotRequired[
        "capo_support.types.communication_type_options_list.CommunicationTypeOptionsList"
    ]
    """<p> A JSON-formatted array that contains the available communication type options, along with the available support timeframes for the given inputs. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCreateCaseOptionsResponse:
    out: DescribeCreateCaseOptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("languageAvailability") is not None:
        out["language_availability"] = data["languageAvailability"]
    if data.get("communicationTypes") is not None:
        import capo_support.types.communication_type_options_list

        out["communication_types"] = (
            capo_support.types.communication_type_options_list._deserialize_aws_json_1_1(
                data["communicationTypes"]
            )
        )
    return out
