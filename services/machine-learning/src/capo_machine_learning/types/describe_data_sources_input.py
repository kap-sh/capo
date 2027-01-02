"""Generated from Smithy shape ``com.amazonaws.machinelearning#DescribeDataSourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.comparator_value
    import capo_machine_learning.types.data_source_filter_variable
    import capo_machine_learning.types.page_limit
    import capo_machine_learning.types.sort_order
    import capo_machine_learning.types.string_type


class DescribeDataSourcesInput(TypedDict, closed=True):
    filter_variable: NotRequired[
        "capo_machine_learning.types.data_source_filter_variable.DataSourceFilterVariable"
    ]
    """<p>Use one of the following variables to filter a list of <code>DataSource</code>:</p> <ul> <li> <p> <code>CreatedAt</code> - Sets the search criteria to <code>DataSource</code> creation dates.</p> </li> <li> <p> <code>Status</code> - Sets the search criteria to <code>DataSource</code> statuses.</p> </li> <li> <p> <code>Name</code> - Sets the search criteria to the contents of <code>DataSource</code> <code>Name</code>.</p> </li> <li> <p> <code>DataUri</code> - Sets the search criteria to the URI of data files used to create the <code>DataSource</code>. The URI can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory.</p> </li> <li> <p> <code>IAMUser</code> - Sets the search criteria to the user account that invoked the <code>DataSource</code> creation.</p> </li> </ul>"""
    eq: NotRequired["capo_machine_learning.types.comparator_value.ComparatorValue"]
    """<p>The equal to operator. The <code>DataSource</code> results will have <code>FilterVariable</code> values that exactly match the value specified with <code>EQ</code>.</p>"""
    gt: NotRequired["capo_machine_learning.types.comparator_value.ComparatorValue"]
    """<p>The greater than operator. The <code>DataSource</code> results will have <code>FilterVariable</code> values that are greater than the value specified with <code>GT</code>.</p>"""
    lt: NotRequired["capo_machine_learning.types.comparator_value.ComparatorValue"]
    """<p>The less than operator. The <code>DataSource</code> results will have <code>FilterVariable</code> values that are less than the value specified with <code>LT</code>.</p>"""
    ge: NotRequired["capo_machine_learning.types.comparator_value.ComparatorValue"]
    """<p>The greater than or equal to operator. The <code>DataSource</code> results will have <code>FilterVariable</code> values that are greater than or equal to the value specified with <code>GE</code>. </p>"""
    le: NotRequired["capo_machine_learning.types.comparator_value.ComparatorValue"]
    """<p>The less than or equal to operator. The <code>DataSource</code> results will have <code>FilterVariable</code> values that are less than or equal to the value specified with <code>LE</code>.</p>"""
    ne: NotRequired["capo_machine_learning.types.comparator_value.ComparatorValue"]
    """<p>The not equal to operator. The <code>DataSource</code> results will have <code>FilterVariable</code> values not equal to the value specified with <code>NE</code>.</p>"""
    prefix: NotRequired["capo_machine_learning.types.comparator_value.ComparatorValue"]
    """<p>A string that is found at the beginning of a variable, such as <code>Name</code> or <code>Id</code>.</p> <p>For example, a <code>DataSource</code> could have the <code>Name</code> <code>2014-09-09-HolidayGiftMailer</code>. To search for this <code>DataSource</code>, select <code>Name</code> for the <code>FilterVariable</code> and any of the following strings for the <code>Prefix</code>: </p> <ul> <li> <p>2014-09</p> </li> <li> <p>2014-09-09</p> </li> <li> <p>2014-09-09-Holiday</p> </li> </ul>"""
    sort_order: NotRequired["capo_machine_learning.types.sort_order.SortOrder"]
    """<p>A two-value parameter that determines the sequence of the resulting list of <code>DataSource</code>.</p> <ul> <li> <p> <code>asc</code> - Arranges the list in ascending order (A-Z, 0-9).</p> </li> <li> <p> <code>dsc</code> - Arranges the list in descending order (Z-A, 9-0).</p> </li> </ul> <p>Results are sorted by <code>FilterVariable</code>.</p>"""
    next_token: NotRequired["capo_machine_learning.types.string_type.StringType"]
    """<p>The ID of the page in the paginated results.</p>"""
    limit: NotRequired["capo_machine_learning.types.page_limit.PageLimit"]
    """<p> The maximum number of <code>DataSource</code> to include in the result.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDataSourcesInput) -> dict:
    out: dict = {}
    if "filter_variable" in value:
        import capo_machine_learning.types.data_source_filter_variable

        out["FilterVariable"] = (
            capo_machine_learning.types.data_source_filter_variable._serialize_aws_json_1_1(
                value["filter_variable"]
            )
        )
    if "eq" in value:
        out["EQ"] = value["eq"]
    if "gt" in value:
        out["GT"] = value["gt"]
    if "lt" in value:
        out["LT"] = value["lt"]
    if "ge" in value:
        out["GE"] = value["ge"]
    if "le" in value:
        out["LE"] = value["le"]
    if "ne" in value:
        out["NE"] = value["ne"]
    if "prefix" in value:
        out["Prefix"] = value["prefix"]
    if "sort_order" in value:
        import capo_machine_learning.types.sort_order

        out["SortOrder"] = (
            capo_machine_learning.types.sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    return out
