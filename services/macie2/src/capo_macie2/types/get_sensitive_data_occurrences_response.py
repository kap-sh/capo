"""Generated from Smithy shape ``com.amazonaws.macie2#GetSensitiveDataOccurrencesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.reveal_request_status
    import capo_macie2.types.sensitive_data_occurrences


class GetSensitiveDataOccurrencesResponse(TypedDict, closed=True):
    error: NotRequired["capo_macie2.types.__string.__string"]
    """<p>If an error occurred when Amazon Macie attempted to retrieve occurrences of sensitive data reported by the finding, a description of the error that occurred. This value is null if the status (status) of the request is PROCESSING or SUCCESS.</p>"""
    sensitive_data_occurrences: NotRequired[
        "capo_macie2.types.sensitive_data_occurrences.SensitiveDataOccurrences"
    ]
    """<p>A map that specifies 1-100 types of sensitive data reported by the finding and, for each type, 1-10 occurrences of sensitive data.</p>"""
    status: NotRequired["capo_macie2.types.reveal_request_status.RevealRequestStatus"]
    """<p>The status of the request to retrieve occurrences of sensitive data reported by the finding. Possible values are:</p> <ul><li><p>ERROR - An error occurred when Amazon Macie attempted to locate, retrieve, or encrypt the sensitive data. The error value indicates the nature of the error that occurred.</p></li> <li><p>PROCESSING - Macie is processing the request.</p></li> <li><p>SUCCESS - Macie successfully located, retrieved, and encrypted the sensitive data.</p></li></ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSensitiveDataOccurrencesResponse:
    out: GetSensitiveDataOccurrencesResponse = {}  # type: ignore[typeddict-item]
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("sensitiveDataOccurrences") is not None:
        import capo_macie2.types.sensitive_data_occurrences

        out["sensitive_data_occurrences"] = (
            capo_macie2.types.sensitive_data_occurrences._deserialize_json(
                data["sensitiveDataOccurrences"]
            )
        )
    if data.get("status") is not None:
        import capo_macie2.types.reveal_request_status

        out["status"] = capo_macie2.types.reveal_request_status._deserialize_json(
            data["status"]
        )
    return out
