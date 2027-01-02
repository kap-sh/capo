"""Generated from Smithy shape ``com.amazonaws.assurance#EnvironmentScope``."""

from typing import Literal, TypeAlias, cast

"""<p>The set of AWS accounts that a governance environment evaluates. Your code should handle values that aren't listed.</p>"""
EnvironmentScope: TypeAlias = Literal[
    "ORGANIZATION",
    "SINGLE_ACCOUNT",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EnvironmentScope) -> str:
    return value


def _deserialize_cbor(data: str) -> EnvironmentScope:
    return cast(EnvironmentScope, data)
