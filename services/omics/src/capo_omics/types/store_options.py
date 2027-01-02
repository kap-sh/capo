"""Generated from Smithy shape ``com.amazonaws.omics#StoreOptions``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_omics.errors import DeserializationError, SerializationError
from capo_omics.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_omics.types.tsv_store_options


class StoreOptionsTsvStoreOptionsMember(TypedDict, closed=True):
    tsvStoreOptions: "capo_omics.types.tsv_store_options.TsvStoreOptions"


StoreOptions: TypeAlias = StoreOptionsTsvStoreOptionsMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: StoreOptions) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"StoreOptions: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "tsvStoreOptions" in value:
        import capo_omics.types.tsv_store_options

        return {
            "tsvStoreOptions": capo_omics.types.tsv_store_options._serialize_json(
                value["tsvStoreOptions"]
            )
        }
    else:
        raise SerializationError("StoreOptions: no variant present")


def _deserialize_json(data: dict) -> StoreOptions:
    if data.get("tsvStoreOptions") is not None:
        import capo_omics.types.tsv_store_options

        return {
            "tsvStoreOptions": capo_omics.types.tsv_store_options._deserialize_json(
                data["tsvStoreOptions"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("StoreOptions: no recognized variant key")
