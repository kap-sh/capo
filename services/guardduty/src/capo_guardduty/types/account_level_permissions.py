"""Generated from Smithy shape ``com.amazonaws.guardduty#AccountLevelPermissions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.block_public_access


class AccountLevelPermissions(TypedDict, closed=True):
    block_public_access: NotRequired[
        "capo_guardduty.types.block_public_access.BlockPublicAccess"
    ]
    """<p>Describes the S3 Block Public Access settings of the bucket's parent account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountLevelPermissions:
    out: AccountLevelPermissions = {}  # type: ignore[typeddict-item]
    if data.get("blockPublicAccess") is not None:
        import capo_guardduty.types.block_public_access

        out["block_public_access"] = (
            capo_guardduty.types.block_public_access._deserialize_json(
                data["blockPublicAccess"]
            )
        )
    return out
