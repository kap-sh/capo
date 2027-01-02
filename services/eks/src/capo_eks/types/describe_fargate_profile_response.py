"""Generated from Smithy shape ``com.amazonaws.eks#DescribeFargateProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.fargate_profile


class DescribeFargateProfileResponse(TypedDict, closed=True):
    fargate_profile: NotRequired["capo_eks.types.fargate_profile.FargateProfile"]
    """<p>The full description of your Fargate profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeFargateProfileResponse:
    out: DescribeFargateProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("fargateProfile") is not None:
        import capo_eks.types.fargate_profile

        out["fargate_profile"] = capo_eks.types.fargate_profile._deserialize_json(
            data["fargateProfile"]
        )
    return out
