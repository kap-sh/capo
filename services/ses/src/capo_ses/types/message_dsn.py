"""Generated from Smithy shape ``com.amazonaws.ses#MessageDsn``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.arrival_date
    import capo_ses.types.extension_field_list
    import capo_ses.types.reporting_mta


class MessageDsn(TypedDict, closed=True):
    reporting_mta: "capo_ses.types.reporting_mta.ReportingMta"
    """<p>The reporting MTA that attempted to deliver the message, formatted as specified in <a href="https://tools.ietf.org/html/rfc3464">RFC 3464</a> (<code>mta-name-type; mta-name</code>). The default value is <code>dns; inbound-smtp.[region].amazonaws.com</code>.</p>"""
    arrival_date: NotRequired["capo_ses.types.arrival_date.ArrivalDate"]
    """<p>When the message was received by the reporting mail transfer agent (MTA), in <a href="https://www.ietf.org/rfc/rfc0822.txt">RFC 822</a> date-time format.</p>"""
    extension_fields: NotRequired[
        "capo_ses.types.extension_field_list.ExtensionFieldList"
    ]
    """<p>Additional X-headers to include in the DSN.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: MessageDsn, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ReportingMta", str(value["reporting_mta"])))
    if "arrival_date" in value:
        import capo_ses.types.arrival_date

        capo_ses.types.arrival_date._serialize_query(
            value["arrival_date"], pairs, f"{key_prefix}ArrivalDate"
        )
    if "extension_fields" in value:
        import capo_ses.types.extension_field_list

        capo_ses.types.extension_field_list._serialize_query(
            value["extension_fields"], pairs, f"{key_prefix}ExtensionFields"
        )
