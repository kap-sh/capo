"""Generated from Smithy shape ``com.amazonaws.ses#MessageTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ses.types.message_tag

MessageTagList: TypeAlias = list["capo_ses.types.message_tag.MessageTag"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: MessageTagList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.message_tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.message_tag._serialize_query(item, pairs, f"{prefix}.member.{n}")


def _serialize_query_flat(
    value: MessageTagList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.message_tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.message_tag._serialize_query(item, pairs, f"{prefix}.{n}")
