"""Generated from Smithy shape ``com.amazonaws.assurance#GetEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_lookup


class GetEnvironmentInput(TypedDict, closed=True):
    lookup: "capo_assurance.types.environment_lookup.EnvironmentLookup"
    """<p>The lookup criteria used to resolve the item.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetEnvironmentInput) -> dict:
    out: dict = {}
    import capo_assurance.types.environment_lookup

    out["lookup"] = capo_assurance.types.environment_lookup._serialize_cbor(
        value["lookup"]
    )
    return out
