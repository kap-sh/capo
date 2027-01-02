"""Generated from Smithy shape ``com.amazonaws.ec2#GetManagedResourceVisibilityResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.managed_resource_visibility_settings


class GetManagedResourceVisibilityResult(TypedDict, closed=True):
    visibility: NotRequired[
        "capo_ec2.types.managed_resource_visibility_settings.ManagedResourceVisibilitySettings"
    ]
    """<p>The managed resource visibility settings for the account.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetManagedResourceVisibilityResult:
    out: GetManagedResourceVisibilityResult = {}  # type: ignore[typeddict-item]
    child_visibility = el.find("visibility")
    if child_visibility is not None:
        import capo_ec2.types.managed_resource_visibility_settings

        out["visibility"] = (
            capo_ec2.types.managed_resource_visibility_settings._deserialize_ec2_query(
                child_visibility
            )
        )
    return out
