"""Generated from Smithy shape ``com.amazonaws.rds#OptionConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.option_configuration

OptionConfigurationList: TypeAlias = list[
    "capo_rds.types.option_configuration.OptionConfiguration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: OptionConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.option_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.option_configuration._serialize_query(
            item, pairs, f"{prefix}.OptionConfiguration.{n}"
        )


def _serialize_query_flat(
    value: OptionConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.option_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.option_configuration._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _redact_sensitive(value: OptionConfigurationList) -> list[Any]:
    import capo_rds.types.option_configuration

    return [
        capo_rds.types.option_configuration._redact_sensitive(item) for item in value
    ]
