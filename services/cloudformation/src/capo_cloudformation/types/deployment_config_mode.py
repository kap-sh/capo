"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeploymentConfigMode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

DeploymentConfigMode: TypeAlias = Literal[
    "STANDARD",
    "EXPRESS",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DeploymentConfigMode) -> str:
    return value


def _from_query_text(text: str) -> DeploymentConfigMode:
    return cast(DeploymentConfigMode, text)


def _serialize_query(
    value: DeploymentConfigMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DeploymentConfigMode:
    return _from_query_text(el.text or "")
