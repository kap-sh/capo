"""Generated from Smithy shape ``com.amazonaws.acm#ListInventoryFindingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.content_hash_identifier
    import capo_acm.types.finding_severity


class ListInventoryFindingsInput(TypedDict, closed=True):
    certificate_identifier: (
        "capo_acm.types.content_hash_identifier.ContentHashIdentifier"
    )
    """The identifier of the certificate whose findings to list, as SearchInventory returns it."""
    severity: NotRequired["capo_acm.types.finding_severity.FindingSeverity"]
    """Return only findings of this severity. Omit it to return findings of every severity."""
    max_results: NotRequired["int"]
    """The maximum number of findings to return, 1 to 100. Defaults to 25."""
    next_token: NotRequired["str"]
    """The NextToken from the previous response, to read the next page."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListInventoryFindingsInput) -> dict:
    out: dict = {}
    out["CertificateIdentifier"] = value["certificate_identifier"]
    if "severity" in value:
        import capo_acm.types.finding_severity

        out["Severity"] = capo_acm.types.finding_severity._serialize_aws_json_1_1(
            value["severity"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
