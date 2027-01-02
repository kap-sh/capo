"""Generated from Smithy shape ``com.amazonaws.supplychain#UpdateDataLakeNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_supplychain.errors import DeserializationError

if TYPE_CHECKING:
    import capo_supplychain.types.data_lake_namespace


class UpdateDataLakeNamespaceResponse(TypedDict, closed=True):
    namespace: "capo_supplychain.types.data_lake_namespace.DataLakeNamespace"
    """<p>The updated namespace details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDataLakeNamespaceResponse:
    out: UpdateDataLakeNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("namespace") is not None:
        import capo_supplychain.types.data_lake_namespace

        out["namespace"] = capo_supplychain.types.data_lake_namespace._deserialize_json(
            data["namespace"]
        )
    else:
        raise DeserializationError("UpdateDataLakeNamespaceResponse.namespace required")
    return out
