"""Generated from Smithy shape ``com.amazonaws.s3#JournalTableConfigurationUpdates``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.record_expiration


class JournalTableConfigurationUpdates(TypedDict, closed=True):
    record_expiration: "capo_s3.types.record_expiration.RecordExpiration"
    """<p> The journal table record expiration settings for the journal table. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: JournalTableConfigurationUpdates, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.record_expiration

    capo_s3.types.record_expiration._serialize_xml(
        value["record_expiration"], el, "RecordExpiration"
    )
