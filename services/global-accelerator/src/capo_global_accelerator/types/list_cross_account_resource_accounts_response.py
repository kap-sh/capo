"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListCrossAccountResourceAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.aws_account_ids


class ListCrossAccountResourceAccountsResponse(TypedDict, closed=True):
    resource_owner_aws_account_ids: NotRequired[
        "capo_global_accelerator.types.aws_account_ids.AwsAccountIds"
    ]
    """<p>The account IDs of principals (resource owners) in a cross-account attachment who can work with resources listed in the same attachment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCrossAccountResourceAccountsResponse:
    out: ListCrossAccountResourceAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceOwnerAwsAccountIds") is not None:
        import capo_global_accelerator.types.aws_account_ids

        out["resource_owner_aws_account_ids"] = (
            capo_global_accelerator.types.aws_account_ids._deserialize_aws_json_1_1(
                data["ResourceOwnerAwsAccountIds"]
            )
        )
    return out
