"""Generated from Smithy shape ``com.amazonaws.m2#DataSetExportConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_m2.errors import SerializationError
from capo_m2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_m2.types.data_set_export_list


class DataSetExportConfigS3LocationMember(TypedDict, closed=True):
    s3Location: "str"


class DataSetExportConfigDataSetsMember(TypedDict, closed=True):
    dataSets: "capo_m2.types.data_set_export_list.DataSetExportList"


DataSetExportConfig: TypeAlias = (
    DataSetExportConfigS3LocationMember
    | DataSetExportConfigDataSetsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetExportConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DataSetExportConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Location" in value:
        return {"s3Location": value["s3Location"]}
    elif "dataSets" in value:
        import capo_m2.types.data_set_export_list

        return {
            "dataSets": capo_m2.types.data_set_export_list._serialize_json(
                value["dataSets"]
            )
        }
    else:
        raise SerializationError("DataSetExportConfig: no variant present")
