"""Generated from Smithy shape ``com.amazonaws.ec2#RegionalSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.string


class RegionalSummary(TypedDict, closed=True):
    region_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services Region.</p>"""
    number_of_matched_accounts: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of accounts in the Region with the same configuration value for the attribute that is most frequently observed.</p>"""
    number_of_unmatched_accounts: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of accounts in the Region with a configuration value different from the most frequently observed value for the attribute.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RegionalSummary:
    out: RegionalSummary = {}  # type: ignore[typeddict-item]
    child_region_name = el.find("regionName")
    if child_region_name is not None:
        out["region_name"] = str(child_region_name.text or "")
    child_number_of_matched_accounts = el.find("numberOfMatchedAccounts")
    if child_number_of_matched_accounts is not None:
        out["number_of_matched_accounts"] = int(
            child_number_of_matched_accounts.text or ""
        )
    child_number_of_unmatched_accounts = el.find("numberOfUnmatchedAccounts")
    if child_number_of_unmatched_accounts is not None:
        out["number_of_unmatched_accounts"] = int(
            child_number_of_unmatched_accounts.text or ""
        )
    return out
