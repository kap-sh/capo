"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_group


class CreateVerifiedAccessGroupResult(TypedDict, closed=True):
    verified_access_group: NotRequired[
        "capo_ec2.types.verified_access_group.VerifiedAccessGroup"
    ]
    """<p>Details about the Verified Access group.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateVerifiedAccessGroupResult:
    out: CreateVerifiedAccessGroupResult = {}  # type: ignore[typeddict-item]
    child_verified_access_group = el.find("verifiedAccessGroup")
    if child_verified_access_group is not None:
        import capo_ec2.types.verified_access_group

        out["verified_access_group"] = (
            capo_ec2.types.verified_access_group._deserialize_ec2_query(
                child_verified_access_group
            )
        )
    return out
