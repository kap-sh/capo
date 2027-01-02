"""Generated from Smithy shape ``com.amazonaws.ssm#DescribePatchBaselinesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.patch_baseline_identity_list


class DescribePatchBaselinesResult(TypedDict, closed=True):
    baseline_identities: NotRequired[
        "capo_ssm.types.patch_baseline_identity_list.PatchBaselineIdentityList"
    ]
    """<p>An array of <code>PatchBaselineIdentity</code> elements.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePatchBaselinesResult:
    out: DescribePatchBaselinesResult = {}  # type: ignore[typeddict-item]
    if data.get("BaselineIdentities") is not None:
        import capo_ssm.types.patch_baseline_identity_list

        out["baseline_identities"] = (
            capo_ssm.types.patch_baseline_identity_list._deserialize_aws_json_1_1(
                data["BaselineIdentities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
