"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeploymentMode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

DeploymentMode: TypeAlias = Literal["REVERT_DRIFT",]


# --- awsQuery ser/de ---
def _to_query_text(value: DeploymentMode) -> str:
    return value


def _from_query_text(text: str) -> DeploymentMode:
    return cast(DeploymentMode, text)


def _serialize_query(
    value: DeploymentMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DeploymentMode:
    return _from_query_text(el.text or "")
