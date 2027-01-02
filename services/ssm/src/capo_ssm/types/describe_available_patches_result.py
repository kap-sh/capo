"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeAvailablePatchesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.patch_list


class DescribeAvailablePatchesResult(TypedDict, closed=True):
    patches: NotRequired["capo_ssm.types.patch_list.PatchList"]
    """<p>An array of patches. Each entry in the array is a patch structure.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAvailablePatchesResult:
    out: DescribeAvailablePatchesResult = {}  # type: ignore[typeddict-item]
    if data.get("Patches") is not None:
        import capo_ssm.types.patch_list

        out["patches"] = capo_ssm.types.patch_list._deserialize_aws_json_1_1(
            data["Patches"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
