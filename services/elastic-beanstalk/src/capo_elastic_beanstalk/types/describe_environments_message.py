"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeEnvironmentsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.environment_id_list
    import capo_elastic_beanstalk.types.environment_names_list
    import capo_elastic_beanstalk.types.include_deleted
    import capo_elastic_beanstalk.types.include_deleted_back_to
    import capo_elastic_beanstalk.types.max_records
    import capo_elastic_beanstalk.types.token
    import capo_elastic_beanstalk.types.version_label


class DescribeEnvironmentsMessage(TypedDict, closed=True):
    application_name: NotRequired[
        "capo_elastic_beanstalk.types.application_name.ApplicationName"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application.</p>"""
    version_label: NotRequired[
        "capo_elastic_beanstalk.types.version_label.VersionLabel"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application version.</p>"""
    environment_ids: NotRequired[
        "capo_elastic_beanstalk.types.environment_id_list.EnvironmentIdList"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified IDs.</p>"""
    environment_names: NotRequired[
        "capo_elastic_beanstalk.types.environment_names_list.EnvironmentNamesList"
    ]
    """<p>If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified names.</p>"""
    include_deleted: NotRequired[
        "capo_elastic_beanstalk.types.include_deleted.IncludeDeleted"
    ]
    """<p>Indicates whether to include deleted environments:</p> <p> <code>true</code>: Environments that have been deleted after <code>IncludedDeletedBackTo</code> are displayed.</p> <p> <code>false</code>: Do not include deleted environments.</p>"""
    included_deleted_back_to: NotRequired[
        "capo_elastic_beanstalk.types.include_deleted_back_to.IncludeDeletedBackTo"
    ]
    """<p> If specified when <code>IncludeDeleted</code> is set to <code>true</code>, then environments deleted after this date are displayed. </p>"""
    max_records: NotRequired["capo_elastic_beanstalk.types.max_records.MaxRecords"]
    """<p>For a paginated request. Specify a maximum number of environments to include in each response.</p> <p>If no <code>MaxRecords</code> is specified, all available environments are retrieved in a single response.</p>"""
    next_token: NotRequired["capo_elastic_beanstalk.types.token.Token"]
    """<p>For a paginated request. Specify a token from a previous response page to retrieve the next response page. All other parameter values must be identical to the ones specified in the initial request.</p> <p>If no <code>NextToken</code> is specified, the first page is retrieved.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeEnvironmentsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "application_name" in value:
        pairs.append((f"{key_prefix}ApplicationName", str(value["application_name"])))
    if "version_label" in value:
        pairs.append((f"{key_prefix}VersionLabel", str(value["version_label"])))
    if "environment_ids" in value:
        import capo_elastic_beanstalk.types.environment_id_list

        capo_elastic_beanstalk.types.environment_id_list._serialize_query(
            value["environment_ids"], pairs, f"{key_prefix}EnvironmentIds"
        )
    if "environment_names" in value:
        import capo_elastic_beanstalk.types.environment_names_list

        capo_elastic_beanstalk.types.environment_names_list._serialize_query(
            value["environment_names"], pairs, f"{key_prefix}EnvironmentNames"
        )
    if "include_deleted" in value:
        pairs.append(
            (
                f"{key_prefix}IncludeDeleted",
                "true" if value["include_deleted"] else "false",
            )
        )
    if "included_deleted_back_to" in value:
        import capo_elastic_beanstalk.types.include_deleted_back_to

        capo_elastic_beanstalk.types.include_deleted_back_to._serialize_query(
            value["included_deleted_back_to"],
            pairs,
            f"{key_prefix}IncludedDeletedBackTo",
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
