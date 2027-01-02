"""Generated from Smithy shape ``com.amazonaws.ec2#GetInstanceTypesFromInstanceRequirementsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.architecture_type_set
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_requirements_request
    import capo_ec2.types.integer
    import capo_ec2.types.string
    import capo_ec2.types.virtualization_type_set


class GetInstanceTypesFromInstanceRequirementsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    architecture_types: NotRequired[
        "capo_ec2.types.architecture_type_set.ArchitectureTypeSet"
    ]
    """<p>The processor architecture type.</p>"""
    virtualization_types: NotRequired[
        "capo_ec2.types.virtualization_type_set.VirtualizationTypeSet"
    ]
    """<p>The virtualization type.</p>"""
    instance_requirements: NotRequired[
        "capo_ec2.types.instance_requirements_request.InstanceRequirementsRequest"
    ]
    """<p>The attributes required for the instance types.</p>"""
    max_results: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination">Pagination</a>.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request.</p>"""
    context: NotRequired["capo_ec2.types.string.String"]
    """<p>Reserved.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: GetInstanceTypesFromInstanceRequirementsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "architecture_types" in value:
        import capo_ec2.types.architecture_type_set

        capo_ec2.types.architecture_type_set._serialize_ec2_query(
            value["architecture_types"], pairs, f"{key_prefix}ArchitectureType"
        )
    if "virtualization_types" in value:
        import capo_ec2.types.virtualization_type_set

        capo_ec2.types.virtualization_type_set._serialize_ec2_query(
            value["virtualization_types"], pairs, f"{key_prefix}VirtualizationType"
        )
    if "instance_requirements" in value:
        import capo_ec2.types.instance_requirements_request

        capo_ec2.types.instance_requirements_request._serialize_ec2_query(
            value["instance_requirements"], pairs, f"{key_prefix}InstanceRequirements"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "context" in value:
        pairs.append((f"{key_prefix}Context", str(value["context"])))
