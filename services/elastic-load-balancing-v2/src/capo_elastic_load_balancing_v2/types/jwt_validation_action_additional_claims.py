"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#JwtValidationActionAdditionalClaims``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim

JwtValidationActionAdditionalClaims: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim.JwtValidationActionAdditionalClaim"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: JwtValidationActionAdditionalClaims,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> JwtValidationActionAdditionalClaims:
    import capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim

    out: JwtValidationActionAdditionalClaims = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim._deserialize_query(
                child
            )
        )
    return out


def _serialize_query_flat(
    value: JwtValidationActionAdditionalClaims,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(
    parent: Element, tag: str
) -> JwtValidationActionAdditionalClaims:
    import capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim

    out: JwtValidationActionAdditionalClaims = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.jwt_validation_action_additional_claim._deserialize_query(
                child
            )
        )
    return out
