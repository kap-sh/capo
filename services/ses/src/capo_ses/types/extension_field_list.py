"""Generated from Smithy shape ``com.amazonaws.ses#ExtensionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ses.types.extension_field

ExtensionFieldList: TypeAlias = list["capo_ses.types.extension_field.ExtensionField"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ExtensionFieldList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.extension_field

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.extension_field._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ExtensionFieldList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.extension_field

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.extension_field._serialize_query(item, pairs, f"{prefix}.{n}")
