"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupRecords``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dns_setup_records_result


class DnsSetupRecords(TypedDict, closed=True):
    dkim: NotRequired["capo_sesv2.types.dns_setup_records_result.DnsSetupRecordsResult"]
    """<p>The outcome for the Easy DKIM record set. This entry is present only when you request DKIM. The value can be one of the following:</p> <ul> <li> <p> <code>INCLUDED</code> – The identity uses Easy DKIM.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>EXTERNAL_KEY</code> – The identity doesn't use Easy DKIM for signing.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>NOT_CONFIGURED</code> – The identity has no DKIM configured.</p> </li> </ul>"""
    mail_from: NotRequired[
        "capo_sesv2.types.dns_setup_records_result.DnsSetupRecordsResult"
    ]
    """<p>The outcome for the custom MAIL FROM record set. This entry is present only when you request MAIL FROM. The value can be one of the following:</p> <ul> <li> <p> <code>INCLUDED</code> – The identity has a custom MAIL FROM domain below the identity.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>NOT_CONFIGURED</code> – The identity has no custom MAIL FROM domain.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>CONFLICT</code> – The custom MAIL FROM domain isn't below the identity.</p> </li> </ul>"""
    dmarc: NotRequired[
        "capo_sesv2.types.dns_setup_records_result.DnsSetupRecordsResult"
    ]
    """<p>The outcome for the DMARC record set. This entry is present only when you request DMARC. The value can be one of the following:</p> <ul> <li> <p> <code>INCLUDED</code> – No DMARC record exists at the identity, or at a parent domain whose DMARC policy a receiver would apply.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>EXISTING_RECORD</code> – A DMARC record already exists there.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>CONFLICT</code> – Amazon SES can't resolve the DNS name.</p> </li> </ul>"""
    tracking: NotRequired[
        "capo_sesv2.types.dns_setup_records_result.DnsSetupRecordsResult"
    ]
    """<p>The outcome for the open and click tracking record set. This entry is present only when you request tracking. The value can be one of the following:</p> <ul> <li> <p> <code>INCLUDED</code> – The tracking subdomain holds no record.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>EXISTING_RECORD</code> – The tracking subdomain already holds a record.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>CONFLICT</code> – The tracking subdomain is the same as the custom MAIL FROM domain, or Amazon SES can't resolve the DNS name.</p> </li> </ul>"""
    bimi: NotRequired["capo_sesv2.types.dns_setup_records_result.DnsSetupRecordsResult"]
    """<p>The outcome for the BIMI record set. This entry is present only when you request BIMI. The value can be one of the following:</p> <ul> <li> <p> <code>INCLUDED</code> – No BIMI record exists at <code>default._bimi</code> below the identity or inherited from its organizational domain.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>EXISTING_RECORD</code> – A BIMI record already exists there.</p> </li> <li> <p> <code>SKIPPED</code> with the reason <code>CONFLICT</code> – Amazon SES can't resolve the DNS name.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupRecords) -> dict:
    out: dict = {}
    if "dkim" in value:
        import capo_sesv2.types.dns_setup_records_result

        out["Dkim"] = capo_sesv2.types.dns_setup_records_result.serialize_json(
            value["dkim"]
        )
    if "mail_from" in value:
        import capo_sesv2.types.dns_setup_records_result

        out["MailFrom"] = capo_sesv2.types.dns_setup_records_result.serialize_json(
            value["mail_from"]
        )
    if "dmarc" in value:
        import capo_sesv2.types.dns_setup_records_result

        out["Dmarc"] = capo_sesv2.types.dns_setup_records_result.serialize_json(
            value["dmarc"]
        )
    if "tracking" in value:
        import capo_sesv2.types.dns_setup_records_result

        out["Tracking"] = capo_sesv2.types.dns_setup_records_result.serialize_json(
            value["tracking"]
        )
    if "bimi" in value:
        import capo_sesv2.types.dns_setup_records_result

        out["Bimi"] = capo_sesv2.types.dns_setup_records_result.serialize_json(
            value["bimi"]
        )
    return out


def deserialize_json(data: dict) -> DnsSetupRecords:
    out: DnsSetupRecords = {}  # type: ignore[typeddict-item]
    if data.get("Dkim") is not None:
        import capo_sesv2.types.dns_setup_records_result

        out["dkim"] = capo_sesv2.types.dns_setup_records_result.deserialize_json(
            data["Dkim"]
        )
    if data.get("MailFrom") is not None:
        import capo_sesv2.types.dns_setup_records_result

        out["mail_from"] = capo_sesv2.types.dns_setup_records_result.deserialize_json(
            data["MailFrom"]
        )
    if data.get("Dmarc") is not None:
        import capo_sesv2.types.dns_setup_records_result

        out["dmarc"] = capo_sesv2.types.dns_setup_records_result.deserialize_json(
            data["Dmarc"]
        )
    if data.get("Tracking") is not None:
        import capo_sesv2.types.dns_setup_records_result

        out["tracking"] = capo_sesv2.types.dns_setup_records_result.deserialize_json(
            data["Tracking"]
        )
    if data.get("Bimi") is not None:
        import capo_sesv2.types.dns_setup_records_result

        out["bimi"] = capo_sesv2.types.dns_setup_records_result.deserialize_json(
            data["Bimi"]
        )
    return out
