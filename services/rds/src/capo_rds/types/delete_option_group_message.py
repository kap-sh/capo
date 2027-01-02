"""Generated from Smithy shape ``com.amazonaws.rds#DeleteOptionGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string


class DeleteOptionGroupMessage(TypedDict, closed=True):
    option_group_name: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the option group to be deleted.</p> <note> <p>You can't delete default option groups.</p> </note>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteOptionGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "option_group_name" in value:
        pairs.append((f"{key_prefix}OptionGroupName", str(value["option_group_name"])))
