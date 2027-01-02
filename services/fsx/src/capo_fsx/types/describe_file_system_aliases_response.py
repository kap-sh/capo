"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeFileSystemAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.aliases
    import capo_fsx.types.next_token


class DescribeFileSystemAliasesResponse(TypedDict, closed=True):
    aliases: NotRequired["capo_fsx.types.aliases.Aliases"]
    """<p>An array of one or more DNS aliases currently associated with the specified file system.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]
    """<p>Present if there are more DNS aliases than returned in the response (String). You can use the <code>NextToken</code> value in a later request to fetch additional descriptions. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFileSystemAliasesResponse:
    out: DescribeFileSystemAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Aliases") is not None:
        import capo_fsx.types.aliases

        out["aliases"] = capo_fsx.types.aliases._deserialize_aws_json_1_1(
            data["Aliases"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
