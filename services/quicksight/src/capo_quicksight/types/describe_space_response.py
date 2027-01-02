"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeSpaceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.public_space_arn
    import capo_quicksight.types.public_space_id
    import capo_quicksight.types.space_contributor_list
    import capo_quicksight.types.space_details


class DescribeSpaceResponse(TypedDict, closed=True):
    space_id: "capo_quicksight.types.public_space_id.PublicSpaceId"
    """<p>The ID of the space.</p>"""
    space_arn: NotRequired["capo_quicksight.types.public_space_arn.PublicSpaceArn"]
    """<p>The ARN of the space.</p>"""
    space: "capo_quicksight.types.space_details.SpaceDetails"
    """<p>The details of the space.</p>"""
    contributors: NotRequired[
        "capo_quicksight.types.space_contributor_list.SpaceContributorList"
    ]
    """<p>A list of contributors to the space.</p>"""
    request_id: NotRequired["str"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSpaceResponse:
    out: DescribeSpaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("spaceId") is not None:
        out["space_id"] = data["spaceId"]
    else:
        out["space_id"] = ""
    if data.get("spaceArn") is not None:
        out["space_arn"] = data["spaceArn"]
    if data.get("Space") is not None:
        import capo_quicksight.types.space_details

        out["space"] = capo_quicksight.types.space_details._deserialize_json(
            data["Space"]
        )
    else:
        raise DeserializationError("DescribeSpaceResponse.space required")
    if data.get("Contributors") is not None:
        import capo_quicksight.types.space_contributor_list

        out["contributors"] = (
            capo_quicksight.types.space_contributor_list._deserialize_json(
                data["Contributors"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out


def _redact_sensitive(value: DescribeSpaceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "space" in value:
        import capo_quicksight.types.space_details

        out["space"] = capo_quicksight.types.space_details._redact_sensitive(
            value["space"]
        )
    return out
