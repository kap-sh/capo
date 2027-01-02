"""Generated from Smithy shape ``com.amazonaws.guardduty#ItemDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.additional_info
    import capo_guardduty.types.non_empty_string
    import capo_guardduty.types.string


class ItemDetails(TypedDict, closed=True):
    resource_arn: NotRequired["capo_guardduty.types.non_empty_string.NonEmptyString"]
    """<p>Amazon Resource Name (ARN) of the resource where the threat was detected.</p>"""
    item_path: NotRequired["capo_guardduty.types.non_empty_string.NonEmptyString"]
    """<p>The path where the threat was detected.</p>"""
    hash: NotRequired["capo_guardduty.types.string.String"]
    """<p>The hash value of the infected item.</p>"""
    additional_info: NotRequired["capo_guardduty.types.additional_info.AdditionalInfo"]
    """<p>Additional information about the detected threat item.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ItemDetails:
    out: ItemDetails = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("itemPath") is not None:
        out["item_path"] = data["itemPath"]
    if data.get("hash") is not None:
        out["hash"] = data["hash"]
    if data.get("additionalInfo") is not None:
        import capo_guardduty.types.additional_info

        out["additional_info"] = capo_guardduty.types.additional_info._deserialize_json(
            data["additionalInfo"]
        )
    return out
