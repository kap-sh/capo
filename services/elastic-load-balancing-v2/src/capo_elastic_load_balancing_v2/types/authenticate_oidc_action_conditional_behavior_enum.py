"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AuthenticateOidcActionConditionalBehaviorEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

AuthenticateOidcActionConditionalBehaviorEnum: TypeAlias = Literal[
    "deny",
    "allow",
    "authenticate",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AuthenticateOidcActionConditionalBehaviorEnum) -> str:
    return value


def _from_query_text(text: str) -> AuthenticateOidcActionConditionalBehaviorEnum:
    return cast(AuthenticateOidcActionConditionalBehaviorEnum, text)


def _serialize_query(
    value: AuthenticateOidcActionConditionalBehaviorEnum,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AuthenticateOidcActionConditionalBehaviorEnum:
    return _from_query_text(el.text or "")
