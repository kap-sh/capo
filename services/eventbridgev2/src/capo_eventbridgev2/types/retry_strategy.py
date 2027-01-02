"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#RetryStrategy``."""

from typing import Literal, TypeAlias, cast

"""<p>Retry strategy — determines which exceptions are retried.</p>"""
RetryStrategy: TypeAlias = Literal["ALL",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RetryStrategy) -> str:
    return value


def _deserialize_cbor(data: str) -> RetryStrategy:
    return cast(RetryStrategy, data)
