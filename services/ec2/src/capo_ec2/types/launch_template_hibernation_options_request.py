"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateHibernationOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean


class LaunchTemplateHibernationOptionsRequest(TypedDict, closed=True):
    configured: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>If you set this parameter to <code>true</code>, the instance is enabled for hibernation.</p> <p>Default: <code>false</code> </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateHibernationOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "configured" in value:
        pairs.append(
            (f"{key_prefix}Configured", "true" if value["configured"] else "false")
        )
