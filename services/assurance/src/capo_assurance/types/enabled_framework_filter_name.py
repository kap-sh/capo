"""Generated from Smithy shape ``com.amazonaws.assurance#EnabledFrameworkFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>An attribute of an enabled framework that <code>ListEnabledFrameworks</code> can filter on. To filter by project, use the <code>project</code> parameter instead.</p>"""
EnabledFrameworkFilterName: TypeAlias = Literal[
    "framework",
    "framework-version",
    "project",
    "type",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnabledFrameworkFilterName) -> str:
    return value


def deserialize_cbor(data: str) -> EnabledFrameworkFilterName:
    return cast(EnabledFrameworkFilterName, data)
