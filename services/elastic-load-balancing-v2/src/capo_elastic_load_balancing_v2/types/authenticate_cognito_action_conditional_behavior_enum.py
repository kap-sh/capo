"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AuthenticateCognitoActionConditionalBehaviorEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

AuthenticateCognitoActionConditionalBehaviorEnum: TypeAlias = Literal[
    "deny",
    "allow",
    "authenticate",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AuthenticateCognitoActionConditionalBehaviorEnum) -> str:
    return value


def _from_query_text(text: str) -> AuthenticateCognitoActionConditionalBehaviorEnum:
    return cast(AuthenticateCognitoActionConditionalBehaviorEnum, text)


def _serialize_query(
    value: AuthenticateCognitoActionConditionalBehaviorEnum,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AuthenticateCognitoActionConditionalBehaviorEnum:
    return _from_query_text(el.text or "")
