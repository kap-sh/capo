"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_definition

StackDefinitions: TypeAlias = list[
    "capo_cloudformation.types.stack_definition.StackDefinition"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: StackDefinitions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_definition

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_definition._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: StackDefinitions, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.stack_definition

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.stack_definition._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
