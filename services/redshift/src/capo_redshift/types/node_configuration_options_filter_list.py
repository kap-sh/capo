"""Generated from Smithy shape ``com.amazonaws.redshift#NodeConfigurationOptionsFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift.types.node_configuration_options_filter

NodeConfigurationOptionsFilterList: TypeAlias = list[
    "capo_redshift.types.node_configuration_options_filter.NodeConfigurationOptionsFilter"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: NodeConfigurationOptionsFilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.node_configuration_options_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.node_configuration_options_filter.serialize_query(
            item, pairs, f"{prefix}.NodeConfigurationOptionsFilter.{n}"
        )


def serialize_query_flat(
    value: NodeConfigurationOptionsFilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.node_configuration_options_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.node_configuration_options_filter.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
