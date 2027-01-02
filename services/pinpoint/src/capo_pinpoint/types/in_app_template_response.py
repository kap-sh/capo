"""Generated from Smithy shape ``com.amazonaws.pinpoint#InAppTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.layout
    import capo_pinpoint.types.list_of_in_app_message_content
    import capo_pinpoint.types.map_of__string
    import capo_pinpoint.types.template_type


class InAppTemplateResponse(TypedDict, closed=True):
    arn: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The resource arn of the template.</p>"""
    content: NotRequired[
        "capo_pinpoint.types.list_of_in_app_message_content.ListOfInAppMessageContent"
    ]
    """<p>The content of the message, can include up to 5 modals. Each modal must contain a message, a header, and background color. ImageUrl and buttons are optional.</p>"""
    creation_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The creation date of the template.</p>"""
    custom_config: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>Custom config to be sent to client.</p>"""
    last_modified_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The last modified date of the template.</p>"""
    layout: NotRequired["capo_pinpoint.types.layout.Layout"]
    """<p>The layout of the message.</p>"""
    tags: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>A string-to-string map of key-value pairs that defines the tags to associate with the message template. Each tag consists of a required tag key and an associated tag value.</p>"""
    template_description: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The description of the template.</p>"""
    template_name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The name of the template.</p>"""
    template_type: NotRequired["capo_pinpoint.types.template_type.TemplateType"]
    """<p>The type of the template.</p>"""
    version: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The version id of the template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InAppTemplateResponse:
    out: InAppTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Content") is not None:
        import capo_pinpoint.types.list_of_in_app_message_content

        out["content"] = (
            capo_pinpoint.types.list_of_in_app_message_content._deserialize_json(
                data["Content"]
            )
        )
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    if data.get("CustomConfig") is not None:
        import capo_pinpoint.types.map_of__string

        out["custom_config"] = capo_pinpoint.types.map_of__string._deserialize_json(
            data["CustomConfig"]
        )
    if data.get("LastModifiedDate") is not None:
        out["last_modified_date"] = data["LastModifiedDate"]
    if data.get("Layout") is not None:
        import capo_pinpoint.types.layout

        out["layout"] = capo_pinpoint.types.layout._deserialize_json(data["Layout"])
    if data.get("tags") is not None:
        import capo_pinpoint.types.map_of__string

        out["tags"] = capo_pinpoint.types.map_of__string._deserialize_json(data["tags"])
    if data.get("TemplateDescription") is not None:
        out["template_description"] = data["TemplateDescription"]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("TemplateType") is not None:
        import capo_pinpoint.types.template_type

        out["template_type"] = capo_pinpoint.types.template_type._deserialize_json(
            data["TemplateType"]
        )
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
