"""Generated from Smithy shape ``com.amazonaws.docdb#CertificateDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.string
    import capo_docdb.types.t_stamp


class CertificateDetails(TypedDict, closed=True):
    ca_identifier: NotRequired["capo_docdb.types.string.String"]
    """<p>The CA identifier of the CA certificate used for the DB instance's server certificate.</p>"""
    valid_till: NotRequired["capo_docdb.types.t_stamp.TStamp"]
    """<p>The expiration date of the DB instance’s server certificate.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CertificateDetails:
    out: CertificateDetails = {}  # type: ignore[typeddict-item]
    child_ca_identifier = el.find("CAIdentifier")
    if child_ca_identifier is not None:
        out["ca_identifier"] = str(child_ca_identifier.text or "")
    child_valid_till = el.find("ValidTill")
    if child_valid_till is not None:
        import capo_docdb.types.t_stamp

        out["valid_till"] = capo_docdb.types.t_stamp._deserialize_query(
            child_valid_till
        )
    return out
