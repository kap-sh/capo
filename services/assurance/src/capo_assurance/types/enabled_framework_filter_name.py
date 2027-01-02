"""Generated from Smithy shape ``com.amazonaws.assurance#EnabledFrameworkFilterName``."""

from typing import Literal, TypeAlias

"""<p>An attribute of an enabled framework that <code>ListEnabledFrameworks</code> can filter on. To filter by project, use the <code>project</code> parameter instead.</p>"""
EnabledFrameworkFilterName: TypeAlias = Literal[
    "framework",
    "framework-version",
    "project",
    "type",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EnabledFrameworkFilterName) -> str:
    return value
