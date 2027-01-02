"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeLaunchTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.describe_launch_templates_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.launch_template_id_string_list
    import capo_ec2.types.launch_template_name_string_list
    import capo_ec2.types.string


class DescribeLaunchTemplatesRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    launch_template_ids: NotRequired[
        "capo_ec2.types.launch_template_id_string_list.LaunchTemplateIdStringList"
    ]
    """<p>One or more launch template IDs.</p>"""
    launch_template_names: NotRequired[
        "capo_ec2.types.launch_template_name_string_list.LaunchTemplateNameStringList"
    ]
    """<p>One or more launch template names.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>One or more filters.</p> <ul> <li> <p> <code>create-time</code> - The time the launch template was created.</p> </li> <li> <p> <code>launch-template-name</code> - The name of the launch template.</p> </li> <li> <p> <code>tag</code>:<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key <code>Owner</code> and the value <code>TeamA</code>, specify <code>tag:Owner</code> for the filter name and <code>TeamA</code> for the filter value.</p> </li> <li> <p> <code>tag-key</code> - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.</p> </li> </ul>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to request the next page of results.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_launch_templates_max_results.DescribeLaunchTemplatesMaxResults"
    ]
    """<p>The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned <code>NextToken</code> value. This value can be between 1 and 200.</p>"""
    include_managed_resources: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether to include managed resources in the output. If this parameter is set to <code>true</code>, the output includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to hidden.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeLaunchTemplatesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "launch_template_ids" in value:
        import capo_ec2.types.launch_template_id_string_list

        capo_ec2.types.launch_template_id_string_list._serialize_ec2_query(
            value["launch_template_ids"], pairs, f"{key_prefix}LaunchTemplateId"
        )
    if "launch_template_names" in value:
        import capo_ec2.types.launch_template_name_string_list

        capo_ec2.types.launch_template_name_string_list._serialize_ec2_query(
            value["launch_template_names"], pairs, f"{key_prefix}LaunchTemplateName"
        )
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "include_managed_resources" in value:
        pairs.append(
            (
                f"{key_prefix}IncludeManagedResources",
                "true" if value["include_managed_resources"] else "false",
            )
        )
