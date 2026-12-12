"""Generated from Smithy shape ``com.amazonaws.ec2#OwnerOrganizationPath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class OwnerOrganizationPath(TypedDict, closed=True):
    path: NotRequired["capo_ec2.types.string.String"]
    """<p>The organization path, in the format of the <code>aws:PrincipalOrgPaths</code> condition key. The path starts with the organization ID and the root ID, followed by the organizational units (OUs) from the root down to the account's parent, for example <code>o-123/r-xxx/ou-def/ou-abc/</code>.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: OwnerOrganizationPath, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "path" in value:
        pairs.append((f"{key_prefix}Path", str(value["path"])))


def deserialize_ec2_query(el: Element) -> OwnerOrganizationPath:
    out: OwnerOrganizationPath = {}  # type: ignore[typeddict-item]
    child_path = el.find("path")
    if child_path is not None:
        out["path"] = str(child_path.text or "")
    return out
