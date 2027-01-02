"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookStatus: TypeAlias = Literal[
    "HOOK_IN_PROGRESS",
    "HOOK_COMPLETE_SUCCEEDED",
    "HOOK_COMPLETE_FAILED",
    "HOOK_FAILED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: HookStatus) -> str:
    return value


def _from_query_text(text: str) -> HookStatus:
    return cast(HookStatus, text)


def _serialize_query(
    value: HookStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> HookStatus:
    return _from_query_text(el.text or "")
