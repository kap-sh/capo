"""Generated from Smithy shape ``com.amazonaws.mwaa#InvokeRestApiResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.rest_api_response


class InvokeRestApiResponse(TypedDict, closed=True):
    rest_api_status_code: NotRequired["int"]
    """<p>The HTTP status code returned by the Apache Airflow REST API call.</p>"""
    rest_api_response: NotRequired["capo_mwaa.types.rest_api_response.RestApiResponse"]
    """<p>The response data from the Apache Airflow REST API call, provided as a JSON object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvokeRestApiResponse:
    out: InvokeRestApiResponse = {}  # type: ignore[typeddict-item]
    if data.get("RestApiStatusCode") is not None:
        out["rest_api_status_code"] = data["RestApiStatusCode"]
    if data.get("RestApiResponse") is not None:
        out["rest_api_response"] = data["RestApiResponse"]
    return out


def _redact_sensitive(value: InvokeRestApiResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rest_api_response" in value:
        out["rest_api_response"] = "*** Sensitive Data Redacted ***"
    return out
