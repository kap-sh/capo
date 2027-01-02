"""Generated from Smithy shape ``com.amazonaws.panorama#PackageImportJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.package_import_job

PackageImportJobList: TypeAlias = list[
    "capo_panorama.types.package_import_job.PackageImportJob"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageImportJobList:
    import capo_panorama.types.package_import_job

    out: PackageImportJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.package_import_job._deserialize_json(item))
    return out
