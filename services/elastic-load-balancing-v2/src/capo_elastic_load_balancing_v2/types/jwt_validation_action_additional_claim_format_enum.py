"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#JwtValidationActionAdditionalClaimFormatEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

JwtValidationActionAdditionalClaimFormatEnum: TypeAlias = Literal[
    "single-string",
    "string-array",
    "space-separated-values",
]


# --- awsQuery ser/de ---
def _to_query_text(value: JwtValidationActionAdditionalClaimFormatEnum) -> str:
    return value


def _from_query_text(text: str) -> JwtValidationActionAdditionalClaimFormatEnum:
    return cast(JwtValidationActionAdditionalClaimFormatEnum, text)


def _serialize_query(
    value: JwtValidationActionAdditionalClaimFormatEnum,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> JwtValidationActionAdditionalClaimFormatEnum:
    return _from_query_text(el.text or "")
