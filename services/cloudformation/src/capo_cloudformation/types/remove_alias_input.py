"""Generated from Smithy shape ``com.amazonaws.cloudformation#RemoveAliasInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.alias_name


class RemoveAliasInput(TypedDict, closed=True):
    alias_name: NotRequired["capo_cloudformation.types.alias_name.AliasName"]
    """<p>The alias name to remove.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveAliasInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "alias_name" in value:
        pairs.append((f"{key_prefix}AliasName", str(value["alias_name"])))
