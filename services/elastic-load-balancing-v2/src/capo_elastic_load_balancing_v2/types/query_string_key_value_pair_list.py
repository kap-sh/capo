"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#QueryStringKeyValuePairList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.query_string_key_value_pair

QueryStringKeyValuePairList: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.query_string_key_value_pair.QueryStringKeyValuePair"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: QueryStringKeyValuePairList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.query_string_key_value_pair

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.query_string_key_value_pair._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> QueryStringKeyValuePairList:
    import capo_elastic_load_balancing_v2.types.query_string_key_value_pair

    out: QueryStringKeyValuePairList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.query_string_key_value_pair._deserialize_query(
                child
            )
        )
    return out


def _serialize_query_flat(
    value: QueryStringKeyValuePairList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.query_string_key_value_pair

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.query_string_key_value_pair._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> QueryStringKeyValuePairList:
    import capo_elastic_load_balancing_v2.types.query_string_key_value_pair

    out: QueryStringKeyValuePairList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.query_string_key_value_pair._deserialize_query(
                child
            )
        )
    return out
