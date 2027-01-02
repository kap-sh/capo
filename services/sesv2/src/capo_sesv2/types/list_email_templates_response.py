"""Generated from Smithy shape ``com.amazonaws.sesv2#ListEmailTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_template_metadata_list
    import capo_sesv2.types.next_token


class ListEmailTemplatesResponse(TypedDict, closed=True):
    templates_metadata: NotRequired[
        "capo_sesv2.types.email_template_metadata_list.EmailTemplateMetadataList"
    ]
    """<p>An array the contains the name and creation time stamp for each template in your Amazon SES account.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token indicating that there are additional email templates available to be listed. Pass this token to a subsequent <code>ListEmailTemplates</code> call to retrieve the next 10 email templates.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEmailTemplatesResponse:
    out: ListEmailTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplatesMetadata") is not None:
        import capo_sesv2.types.email_template_metadata_list

        out["templates_metadata"] = (
            capo_sesv2.types.email_template_metadata_list._deserialize_json(
                data["TemplatesMetadata"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
