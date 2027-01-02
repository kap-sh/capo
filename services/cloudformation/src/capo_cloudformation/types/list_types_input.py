"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListTypesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.deprecated_status
    import capo_cloudformation.types.max_results
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.provisioning_type
    import capo_cloudformation.types.registry_type
    import capo_cloudformation.types.type_filters
    import capo_cloudformation.types.visibility


class ListTypesInput(TypedDict, closed=True):
    visibility: NotRequired["capo_cloudformation.types.visibility.Visibility"]
    """<p>The scope at which the extensions are visible and usable in CloudFormation operations.</p> <p>Valid values include:</p> <ul> <li> <p> <code>PRIVATE</code>: Extensions that are visible and usable within this account and Region. This includes:</p> <ul> <li> <p>Private extensions you have registered in this account and Region.</p> </li> <li> <p>Public extensions that you have activated in this account and Region.</p> </li> </ul> </li> <li> <p> <code>PUBLIC</code>: Extensions that are publicly visible and available to be activated within any Amazon Web Services account. This includes extensions from Amazon Web Services and third-party publishers.</p> </li> </ul> <p>The default is <code>PRIVATE</code>.</p>"""
    provisioning_type: NotRequired[
        "capo_cloudformation.types.provisioning_type.ProvisioningType"
    ]
    """<p>For resource types, the provisioning behavior of the resource type. CloudFormation determines the provisioning type during registration, based on the types of handlers in the schema handler package submitted.</p> <p>Valid values include:</p> <ul> <li> <p> <code>FULLY_MUTABLE</code>: The resource type includes an update handler to process updates to the type during stack update operations.</p> </li> <li> <p> <code>IMMUTABLE</code>: The resource type doesn't include an update handler, so the type can't be updated and must instead be replaced during stack update operations.</p> </li> <li> <p> <code>NON_PROVISIONABLE</code>: The resource type doesn't include create, read, and delete handlers, and therefore can't actually be provisioned.</p> </li> </ul> <p>The default is <code>FULLY_MUTABLE</code>.</p>"""
    deprecated_status: NotRequired[
        "capo_cloudformation.types.deprecated_status.DeprecatedStatus"
    ]
    """<p>The deprecation status of the extension that you want to get summary information about.</p> <p>Valid values include:</p> <ul> <li> <p> <code>LIVE</code>: The extension is registered for use in CloudFormation operations.</p> </li> <li> <p> <code>DEPRECATED</code>: The extension has been deregistered and can no longer be used in CloudFormation operations.</p> </li> </ul>"""
    type: NotRequired["capo_cloudformation.types.registry_type.RegistryType"]
    """<p>The type of extension.</p>"""
    filters: NotRequired["capo_cloudformation.types.type_filters.TypeFilters"]
    """<p>Filter criteria to use in determining which extensions to return.</p> <p>Filters must be compatible with <code>Visibility</code> to return valid results. For example, specifying <code>AWS_TYPES</code> for <code>Category</code> and <code>PRIVATE</code> for <code>Visibility</code> returns an empty list of types, but specifying <code>PUBLIC</code> for <code>Visibility</code> returns the desired list.</p>"""
    max_results: NotRequired["capo_cloudformation.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can assign to the <code>NextToken</code> request parameter to get the next set of results.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListTypesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "visibility" in value:
        import capo_cloudformation.types.visibility

        capo_cloudformation.types.visibility._serialize_query(
            value["visibility"], pairs, f"{key_prefix}Visibility"
        )
    if "provisioning_type" in value:
        import capo_cloudformation.types.provisioning_type

        capo_cloudformation.types.provisioning_type._serialize_query(
            value["provisioning_type"], pairs, f"{key_prefix}ProvisioningType"
        )
    if "deprecated_status" in value:
        import capo_cloudformation.types.deprecated_status

        capo_cloudformation.types.deprecated_status._serialize_query(
            value["deprecated_status"], pairs, f"{key_prefix}DeprecatedStatus"
        )
    if "type" in value:
        import capo_cloudformation.types.registry_type

        capo_cloudformation.types.registry_type._serialize_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "filters" in value:
        import capo_cloudformation.types.type_filters

        capo_cloudformation.types.type_filters._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
