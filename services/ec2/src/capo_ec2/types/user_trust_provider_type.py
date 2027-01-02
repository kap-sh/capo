"""Generated from Smithy shape ``com.amazonaws.ec2#UserTrustProviderType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

UserTrustProviderType: TypeAlias = Literal[
    "iam-identity-center",
    "oidc",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: UserTrustProviderType) -> str:
    return value


def _from_ec2_query_text(text: str) -> UserTrustProviderType:
    return cast(UserTrustProviderType, text)


def _serialize_ec2_query(
    value: UserTrustProviderType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> UserTrustProviderType:
    return _from_ec2_query_text(el.text or "")
