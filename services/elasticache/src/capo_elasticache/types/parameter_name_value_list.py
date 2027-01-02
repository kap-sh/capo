"""Generated from Smithy shape ``com.amazonaws.elasticache#ParameterNameValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.parameter_name_value

ParameterNameValueList: TypeAlias = list[
    "capo_elasticache.types.parameter_name_value.ParameterNameValue"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ParameterNameValueList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.parameter_name_value

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.parameter_name_value._serialize_query(
            item, pairs, f"{prefix}.ParameterNameValue.{n}"
        )


def _serialize_query_flat(
    value: ParameterNameValueList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.parameter_name_value

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.parameter_name_value._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
