"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ListPreviewRotationShiftsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.pagination_token
    import capo_ssm_contacts.types.rotation_shifts


class ListPreviewRotationShiftsResult(TypedDict, closed=True):
    rotation_shifts: NotRequired[
        "capo_ssm_contacts.types.rotation_shifts.RotationShifts"
    ]
    """<p>Details about a rotation shift, including times, types, and contacts.</p>"""
    next_token: NotRequired["capo_ssm_contacts.types.pagination_token.PaginationToken"]
    """<p>The token for the next set of items to return. This token is used to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPreviewRotationShiftsResult:
    out: ListPreviewRotationShiftsResult = {}  # type: ignore[typeddict-item]
    if data.get("RotationShifts") is not None:
        import capo_ssm_contacts.types.rotation_shifts

        out["rotation_shifts"] = (
            capo_ssm_contacts.types.rotation_shifts._deserialize_aws_json_1_1(
                data["RotationShifts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
