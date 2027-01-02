"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListImportsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.export_name
    import capo_cloudformation.types.next_token


class ListImportsInput(TypedDict, closed=True):
    export_name: NotRequired["capo_cloudformation.types.export_name.ExportName"]
    """<p>The name of the exported output value. CloudFormation returns the stack names that are importing this value.</p>"""
    next_token: NotRequired["capo_cloudformation.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListImportsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "export_name" in value:
        pairs.append((f"{key_prefix}ExportName", str(value["export_name"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
