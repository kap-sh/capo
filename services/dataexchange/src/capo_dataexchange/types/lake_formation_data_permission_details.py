"""Generated from Smithy shape ``com.amazonaws.dataexchange#LakeFormationDataPermissionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.lf_tag_policy_details


class LakeFormationDataPermissionDetails(TypedDict, closed=True):
    lf_tag_policy: NotRequired[
        "capo_dataexchange.types.lf_tag_policy_details.LFTagPolicyDetails"
    ]
    """<p>Details about the LF-tag policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LakeFormationDataPermissionDetails:
    out: LakeFormationDataPermissionDetails = {}  # type: ignore[typeddict-item]
    if data.get("LFTagPolicy") is not None:
        import capo_dataexchange.types.lf_tag_policy_details

        out["lf_tag_policy"] = (
            capo_dataexchange.types.lf_tag_policy_details._deserialize_json(
                data["LFTagPolicy"]
            )
        )
    return out
