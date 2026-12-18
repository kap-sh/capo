"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class ListTemplatesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The string that specifies which page of results to return in a paginated response. This parameter is not supported for application, campaign, and journey metrics.</p>"""
    page_size: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The maximum number of items to include in each page of a paginated response. This parameter is not supported for application, campaign, and journey metrics.</p>"""
    prefix: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The substring to match in the names of the message templates to include in the results. If you specify this value, Amazon Pinpoint returns only those templates whose names begin with the value that you specify.</p>"""
    template_type: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The type of message template to include in the results. Valid values are: EMAIL, PUSH, SMS, and VOICE. To include all types of templates in the results, don't include this parameter in your request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTemplatesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTemplatesRequest:
    out: ListTemplatesRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PageSize") is not None:
        out["page_size"] = data["PageSize"]
    if data.get("Prefix") is not None:
        out["prefix"] = data["Prefix"]
    if data.get("TemplateType") is not None:
        out["template_type"] = data["TemplateType"]
    return out
