"""Generated from Smithy shape ``com.amazonaws.transfer#DescribeProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_transfer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_transfer.types.described_profile


class DescribeProfileResponse(TypedDict, closed=True):
    profile: "capo_transfer.types.described_profile.DescribedProfile"
    """<p>The details of the specified profile, returned as an object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeProfileResponse:
    out: DescribeProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Profile") is not None:
        import capo_transfer.types.described_profile

        out["profile"] = (
            capo_transfer.types.described_profile._deserialize_aws_json_1_1(
                data["Profile"]
            )
        )
    else:
        raise DeserializationError("DescribeProfileResponse.profile required")
    return out
