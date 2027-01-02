"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessInstanceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_instance


class CreateVerifiedAccessInstanceResult(TypedDict, closed=True):
    verified_access_instance: NotRequired[
        "capo_ec2.types.verified_access_instance.VerifiedAccessInstance"
    ]
    """<p>Details about the Verified Access instance.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateVerifiedAccessInstanceResult:
    out: CreateVerifiedAccessInstanceResult = {}  # type: ignore[typeddict-item]
    child_verified_access_instance = el.find("verifiedAccessInstance")
    if child_verified_access_instance is not None:
        import capo_ec2.types.verified_access_instance

        out["verified_access_instance"] = (
            capo_ec2.types.verified_access_instance._deserialize_ec2_query(
                child_verified_access_instance
            )
        )
    return out
