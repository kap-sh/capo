"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeChangeSetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.change_set_name_or_id
    import capo_cloudformation.types.include_property_values
    import capo_cloudformation.types.next_token
    import capo_cloudformation.types.stack_name_or_id


class DescribeChangeSetInput(TypedDict, closed=True):
    change_set_name: NotRequired[
        "capo_cloudformation.types.change_set_name_or_id.ChangeSetNameOrId"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the change set that you want to describe.</p>"""
    stack_name: NotRequired["capo_cloudformation.types.stack_name_or_id.StackNameOrId"]
    """<p>If you specified the name of a change set, specify the stack name or ID (ARN) of the change set you want to describe.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    include_property_values: NotRequired[
        "capo_cloudformation.types.include_property_values.IncludePropertyValues"
    ]
    """<p>If <code>true</code>, the returned changes include detailed changes in the property values.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeChangeSetInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "change_set_name" in value:
        pairs.append((f"{key_prefix}ChangeSetName", str(value["change_set_name"])))
    if "stack_name" in value:
        pairs.append((f"{key_prefix}StackName", str(value["stack_name"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "include_property_values" in value:
        pairs.append(
            (
                f"{key_prefix}IncludePropertyValues",
                "true" if value["include_property_values"] else "false",
            )
        )
