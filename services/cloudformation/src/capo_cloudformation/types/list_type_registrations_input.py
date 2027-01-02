"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListTypeRegistrationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.max_results
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.registration_status
    import capo_cloudformation.types.registry_type
    import capo_cloudformation.types.type_arn
    import capo_cloudformation.types.type_name


class ListTypeRegistrationsInput(TypedDict, closed=True):
    type: NotRequired["capo_cloudformation.types.registry_type.RegistryType"]
    """<p>The kind of extension.</p> <p>Conditional: You must specify either <code>TypeName</code> and <code>Type</code>, or <code>Arn</code>.</p>"""
    type_name: NotRequired["capo_cloudformation.types.type_name.TypeName"]
    """<p>The name of the extension.</p> <p>Conditional: You must specify either <code>TypeName</code> and <code>Type</code>, or <code>Arn</code>.</p>"""
    type_arn: NotRequired["capo_cloudformation.types.type_arn.TypeArn"]
    """<p>The Amazon Resource Name (ARN) of the extension.</p> <p>Conditional: You must specify either <code>TypeName</code> and <code>Type</code>, or <code>Arn</code>.</p>"""
    registration_status_filter: NotRequired[
        "capo_cloudformation.types.registration_status.RegistrationStatus"
    ]
    """<p>The current status of the extension registration request.</p> <p>The default is <code>IN_PROGRESS</code>.</p>"""
    max_results: NotRequired["capo_cloudformation.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a <code>NextToken</code> value that you can assign to the <code>NextToken</code> request parameter to get the next set of results.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListTypeRegistrationsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        import capo_cloudformation.types.registry_type

        capo_cloudformation.types.registry_type._serialize_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "type_name" in value:
        pairs.append((f"{key_prefix}TypeName", str(value["type_name"])))
    if "type_arn" in value:
        pairs.append((f"{key_prefix}TypeArn", str(value["type_arn"])))
    if "registration_status_filter" in value:
        import capo_cloudformation.types.registration_status

        capo_cloudformation.types.registration_status._serialize_query(
            value["registration_status_filter"],
            pairs,
            f"{key_prefix}RegistrationStatusFilter",
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
