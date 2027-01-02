"""Generated from Smithy shape ``com.amazonaws.ec2#AttributeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.regional_summary_list
    import capo_ec2.types.string


class AttributeSummary(TypedDict, closed=True):
    attribute_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the attribute.</p>"""
    most_frequent_value: NotRequired["capo_ec2.types.string.String"]
    """<p>The configuration value that is most frequently observed for the attribute.</p>"""
    number_of_matched_accounts: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of accounts with the same configuration value for the attribute that is most frequently observed.</p>"""
    number_of_unmatched_accounts: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of accounts with a configuration value different from the most frequently observed value for the attribute.</p>"""
    regional_summaries: NotRequired[
        "capo_ec2.types.regional_summary_list.RegionalSummaryList"
    ]
    """<p>The summary report for each Region for the attribute.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AttributeSummary:
    out: AttributeSummary = {}  # type: ignore[typeddict-item]
    child_attribute_name = el.find("attributeName")
    if child_attribute_name is not None:
        out["attribute_name"] = str(child_attribute_name.text or "")
    child_most_frequent_value = el.find("mostFrequentValue")
    if child_most_frequent_value is not None:
        out["most_frequent_value"] = str(child_most_frequent_value.text or "")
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
    child_regional_summaries = el.find("regionalSummarySet")
    if child_regional_summaries is not None:
        import capo_ec2.types.regional_summary_list

        out["regional_summaries"] = (
            capo_ec2.types.regional_summary_list._deserialize_ec2_query(
                child_regional_summaries
            )
        )
    return out
