"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfS3DataAccesses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.s3_data_access_details

ListOfS3DataAccesses: TypeAlias = list[
    "capo_dataexchange.types.s3_data_access_details.S3DataAccessDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfS3DataAccesses) -> list:
    import capo_dataexchange.types.s3_data_access_details

    out: list = []
    for item in value:
        out.append(capo_dataexchange.types.s3_data_access_details._serialize_json(item))
    return out
