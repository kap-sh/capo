"""Generated from Smithy shape ``com.amazonaws.pinpoint#TemplateVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.list_of_template_version_response


class TemplateVersionsResponse(TypedDict, closed=True):
    item: NotRequired[
        "capo_pinpoint.types.list_of_template_version_response.ListOfTemplateVersionResponse"
    ]
    """<p>An array of responses, one for each version of the message template.</p>"""
    message: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The message that's returned from the API for the request to retrieve information about all the versions of the message template.</p>"""
    next_token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""
    request_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the request to retrieve information about all the versions of the message template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateVersionsResponse:
    out: TemplateVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Item") is not None:
        import capo_pinpoint.types.list_of_template_version_response

        out["item"] = (
            capo_pinpoint.types.list_of_template_version_response._deserialize_json(
                data["Item"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestID") is not None:
        out["request_id"] = data["RequestID"]
    return out
