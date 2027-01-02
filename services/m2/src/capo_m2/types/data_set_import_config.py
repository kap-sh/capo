"""Generated from Smithy shape ``com.amazonaws.m2#DataSetImportConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_m2.errors import SerializationError
from capo_m2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_m2.types.data_set_import_list
    import capo_m2.types.string2000


class DataSetImportConfigS3LocationMember(TypedDict, closed=True):
    s3Location: "capo_m2.types.string2000.String2000"


class DataSetImportConfigDataSetsMember(TypedDict, closed=True):
    dataSets: "capo_m2.types.data_set_import_list.DataSetImportList"


DataSetImportConfig: TypeAlias = (
    DataSetImportConfigS3LocationMember
    | DataSetImportConfigDataSetsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetImportConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DataSetImportConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Location" in value:
        return {"s3Location": value["s3Location"]}
    elif "dataSets" in value:
        import capo_m2.types.data_set_import_list

        return {
            "dataSets": capo_m2.types.data_set_import_list._serialize_json(
                value["dataSets"]
            )
        }
    else:
        raise SerializationError("DataSetImportConfig: no variant present")
