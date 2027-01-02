"""Generated from Smithy shape ``com.amazonaws.ses#CloudWatchDimensionConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.cloud_watch_dimension_configuration

CloudWatchDimensionConfigurations: TypeAlias = list[
    "capo_ses.types.cloud_watch_dimension_configuration.CloudWatchDimensionConfiguration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: CloudWatchDimensionConfigurations, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.cloud_watch_dimension_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.cloud_watch_dimension_configuration._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> CloudWatchDimensionConfigurations:
    import capo_ses.types.cloud_watch_dimension_configuration

    out: CloudWatchDimensionConfigurations = []
    for child in el.findall("member"):
        out.append(
            capo_ses.types.cloud_watch_dimension_configuration._deserialize_query(child)
        )
    return out


def _serialize_query_flat(
    value: CloudWatchDimensionConfigurations, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.cloud_watch_dimension_configuration

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.cloud_watch_dimension_configuration._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(
    parent: Element, tag: str
) -> CloudWatchDimensionConfigurations:
    import capo_ses.types.cloud_watch_dimension_configuration

    out: CloudWatchDimensionConfigurations = []
    for child in parent.findall(tag):
        out.append(
            capo_ses.types.cloud_watch_dimension_configuration._deserialize_query(child)
        )
    return out
