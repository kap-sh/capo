"""Generated from Smithy shape ``com.amazonaws.coda#GetAccessGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn


class GetAccessGroupInput(TypedDict, closed=True):
    access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group to return.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetAccessGroupInput) -> dict:
    out: dict = {}
    out["AccessGroupArn"] = value["access_group_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetAccessGroupInput:
    out: GetAccessGroupInput = {}  # type: ignore[typeddict-item]
    if data.get("AccessGroupArn") is not None:
        out["access_group_arn"] = data["AccessGroupArn"]
    else:
        out["access_group_arn"] = ""
    return out
