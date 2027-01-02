"""Generated from Smithy shape ``com.amazonaws.ses#BulkEmailDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.destination
    import capo_ses.types.message_tag_list
    import capo_ses.types.template_data


class BulkEmailDestination(TypedDict, closed=True):
    destination: "capo_ses.types.destination.Destination"
    replacement_tags: NotRequired["capo_ses.types.message_tag_list.MessageTagList"]
    """<p>A list of tags, in the form of name/value pairs, to apply to an email that you send using <code>SendBulkTemplatedEmail</code>. Tags correspond to characteristics of the email that you define, so that you can publish email sending events.</p>"""
    replacement_template_data: NotRequired["capo_ses.types.template_data.TemplateData"]
    """<p>A list of replacement values to apply to the template. This parameter is a JSON object, typically consisting of key-value pairs in which the keys correspond to replacement tags in the email template.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: BulkEmailDestination, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_ses.types.destination

    capo_ses.types.destination._serialize_query(
        value["destination"], pairs, f"{key_prefix}Destination"
    )
    if "replacement_tags" in value:
        import capo_ses.types.message_tag_list

        capo_ses.types.message_tag_list._serialize_query(
            value["replacement_tags"], pairs, f"{key_prefix}ReplacementTags"
        )
    if "replacement_template_data" in value:
        pairs.append(
            (
                f"{key_prefix}ReplacementTemplateData",
                str(value["replacement_template_data"]),
            )
        )
