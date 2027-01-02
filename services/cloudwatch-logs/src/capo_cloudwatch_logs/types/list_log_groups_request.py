"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ListLogGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.account_ids
    import capo_cloudwatch_logs.types.data_source_filters
    import capo_cloudwatch_logs.types.field_index_names
    import capo_cloudwatch_logs.types.include_linked_accounts
    import capo_cloudwatch_logs.types.list_limit
    import capo_cloudwatch_logs.types.log_group_class
    import capo_cloudwatch_logs.types.log_group_name_regex_pattern
    import capo_cloudwatch_logs.types.next_token
    import capo_cloudwatch_logs.types.tag_filters


class ListLogGroupsRequest(TypedDict, closed=True):
    log_group_name_pattern: NotRequired[
        "capo_cloudwatch_logs.types.log_group_name_regex_pattern.LogGroupNameRegexPattern"
    ]
    """<p>Use this parameter to limit the returned log groups to only those with names that match the pattern that you specify. This parameter is a regular expression that can match prefixes and substrings, and supports wildcard matching and matching multiple patterns, as in the following examples. </p> <ul> <li> <p>Use <code>^</code> to match log group names by prefix.</p> </li> <li> <p>For a substring match, specify the string to match. All matches are case sensitive</p> </li> <li> <p>To match multiple patterns, separate them with a <code>|</code> as in the example <code>^/aws/lambda|discovery</code> </p> </li> </ul> <p>You can specify as many as five different regular expression patterns in this field, each of which must be between 3 and 24 characters. You can include the <code>^</code> symbol as many as five times, and include the <code>|</code> symbol as many as four times.</p>"""
    log_group_class: NotRequired[
        "capo_cloudwatch_logs.types.log_group_class.LogGroupClass"
    ]
    """<p>Use this parameter to limit the results to only those log groups in the specified log group class. If you omit this parameter, log groups of all classes can be returned.</p>"""
    include_linked_accounts: NotRequired[
        "capo_cloudwatch_logs.types.include_linked_accounts.IncludeLinkedAccounts"
    ]
    """<p>If you are using a monitoring account, set this to <code>true</code> to have the operation return log groups in the accounts listed in <code>accountIdentifiers</code>.</p> <p>If this parameter is set to <code>true</code> and <code>accountIdentifiers</code> contains a null value, the operation returns all log groups in the monitoring account and all log groups in all source accounts that are linked to the monitoring account. </p> <p>The default for this parameter is <code>false</code>.</p>"""
    account_identifiers: NotRequired[
        "capo_cloudwatch_logs.types.account_ids.AccountIds"
    ]
    """<p>When <code>includeLinkedAccounts</code> is set to <code>true</code>, use this parameter to specify the list of accounts to search. You can specify as many as 20 account IDs in the array.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    limit: NotRequired["capo_cloudwatch_logs.types.list_limit.ListLimit"]
    """<p>The maximum number of log groups to return. If you omit this parameter, the default is up to 50 log groups.</p>"""
    data_sources: NotRequired[
        "capo_cloudwatch_logs.types.data_source_filters.DataSourceFilters"
    ]
    """<p>An array of data source filters to filter log groups by their associated data sources. You can filter by data source name, type, or both. Multiple filters within the same dimension are combined with OR logic, while filters across different dimensions are combined with AND logic.</p>"""
    field_index_names: NotRequired[
        "capo_cloudwatch_logs.types.field_index_names.FieldIndexNames"
    ]
    """<p>An array of field index names to filter log groups that have specific field indexes. Only log groups containing all specified field indexes are returned. You can specify 1 to 20 field index names, each with 1 to 512 characters.</p>"""
    log_group_tags: NotRequired["capo_cloudwatch_logs.types.tag_filters.TagFilters"]
    """<p>An array of tag filters to return only log groups that have specific tags. Multiple filters are combined with AND logic.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListLogGroupsRequest) -> dict:
    out: dict = {}
    if "log_group_name_pattern" in value:
        out["logGroupNamePattern"] = value["log_group_name_pattern"]
    if "log_group_class" in value:
        import capo_cloudwatch_logs.types.log_group_class

        out["logGroupClass"] = (
            capo_cloudwatch_logs.types.log_group_class._serialize_aws_json_1_1(
                value["log_group_class"]
            )
        )
    if "include_linked_accounts" in value:
        out["includeLinkedAccounts"] = value["include_linked_accounts"]
    if "account_identifiers" in value:
        import capo_cloudwatch_logs.types.account_ids

        out["accountIdentifiers"] = (
            capo_cloudwatch_logs.types.account_ids._serialize_aws_json_1_1(
                value["account_identifiers"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "limit" in value:
        out["limit"] = value["limit"]
    if "data_sources" in value:
        import capo_cloudwatch_logs.types.data_source_filters

        out["dataSources"] = (
            capo_cloudwatch_logs.types.data_source_filters._serialize_aws_json_1_1(
                value["data_sources"]
            )
        )
    if "field_index_names" in value:
        import capo_cloudwatch_logs.types.field_index_names

        out["fieldIndexNames"] = (
            capo_cloudwatch_logs.types.field_index_names._serialize_aws_json_1_1(
                value["field_index_names"]
            )
        )
    if "log_group_tags" in value:
        import capo_cloudwatch_logs.types.tag_filters

        out["logGroupTags"] = (
            capo_cloudwatch_logs.types.tag_filters._serialize_aws_json_1_1(
                value["log_group_tags"]
            )
        )
    return out
