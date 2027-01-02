"""Generated from Smithy shape ``com.amazonaws.organizations#ResendOneTimePasscodeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.passcodes_remaining


class ResendOneTimePasscodeResponse(TypedDict, closed=True):
    passcodes_remaining: NotRequired[
        "capo_organizations.types.passcodes_remaining.PasscodesRemaining"
    ]
    """<p>The number of new passcodes that you can still request for this resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResendOneTimePasscodeResponse:
    out: ResendOneTimePasscodeResponse = {}  # type: ignore[typeddict-item]
    if data.get("PasscodesRemaining") is not None:
        out["passcodes_remaining"] = data["PasscodesRemaining"]
    return out
