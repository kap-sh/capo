"""Generated from Smithy shape ``com.amazonaws.ses#ConfigurationSetAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ses.types.configuration_set_attribute

ConfigurationSetAttributeList: TypeAlias = list[
    "capo_ses.types.configuration_set_attribute.ConfigurationSetAttribute"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ConfigurationSetAttributeList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.configuration_set_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.configuration_set_attribute._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ConfigurationSetAttributeList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.configuration_set_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.configuration_set_attribute._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
