"""Generated from Smithy shape ``com.amazonaws.rds#MinimumEngineVersionPerAllowedValueList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.minimum_engine_version_per_allowed_value

MinimumEngineVersionPerAllowedValueList: TypeAlias = list[
    "capo_rds.types.minimum_engine_version_per_allowed_value.MinimumEngineVersionPerAllowedValue"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MinimumEngineVersionPerAllowedValueList:
    import capo_rds.types.minimum_engine_version_per_allowed_value

    out: MinimumEngineVersionPerAllowedValueList = []
    for child in el.findall("MinimumEngineVersionPerAllowedValue"):
        out.append(
            capo_rds.types.minimum_engine_version_per_allowed_value._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> MinimumEngineVersionPerAllowedValueList:
    import capo_rds.types.minimum_engine_version_per_allowed_value

    out: MinimumEngineVersionPerAllowedValueList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.minimum_engine_version_per_allowed_value._deserialize_query(
                child
            )
        )
    return out
