"""Generated from Smithy shape ``com.amazonaws.ec2#EnableImageBlockPublicAccessResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_block_public_access_enabled_state


class EnableImageBlockPublicAccessResult(TypedDict, closed=True):
    image_block_public_access_state: NotRequired[
        "capo_ec2.types.image_block_public_access_enabled_state.ImageBlockPublicAccessEnabledState"
    ]
    """<p>Returns <code>block-new-sharing</code> if the request succeeds; otherwise, it returns an error.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EnableImageBlockPublicAccessResult:
    out: EnableImageBlockPublicAccessResult = {}  # type: ignore[typeddict-item]
    child_image_block_public_access_state = el.find("imageBlockPublicAccessState")
    if child_image_block_public_access_state is not None:
        import capo_ec2.types.image_block_public_access_enabled_state

        out["image_block_public_access_state"] = (
            capo_ec2.types.image_block_public_access_enabled_state._deserialize_ec2_query(
                child_image_block_public_access_state
            )
        )
    return out
