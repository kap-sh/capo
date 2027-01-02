"""Generated from Smithy shape ``com.amazonaws.panorama#CreatePackageImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.client_token
    import capo_panorama.types.job_tags_list
    import capo_panorama.types.package_import_job_input_config
    import capo_panorama.types.package_import_job_output_config
    import capo_panorama.types.package_import_job_type


class CreatePackageImportJobRequest(TypedDict, closed=True):
    job_type: "capo_panorama.types.package_import_job_type.PackageImportJobType"
    """<p>A job type for the package import job.</p>"""
    input_config: "capo_panorama.types.package_import_job_input_config.PackageImportJobInputConfig"
    """<p>An input config for the package import job.</p>"""
    output_config: "capo_panorama.types.package_import_job_output_config.PackageImportJobOutputConfig"
    """<p>An output config for the package import job.</p>"""
    client_token: "capo_panorama.types.client_token.ClientToken"
    """<p>A client token for the package import job.</p>"""
    job_tags: NotRequired["capo_panorama.types.job_tags_list.JobTagsList"]
    """<p>Tags for the package import job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePackageImportJobRequest) -> dict:
    out: dict = {}
    out["JobType"] = value["job_type"]
    import capo_panorama.types.package_import_job_input_config

    out["InputConfig"] = (
        capo_panorama.types.package_import_job_input_config._serialize_json(
            value["input_config"]
        )
    )
    import capo_panorama.types.package_import_job_output_config

    out["OutputConfig"] = (
        capo_panorama.types.package_import_job_output_config._serialize_json(
            value["output_config"]
        )
    )
    out["ClientToken"] = value["client_token"]
    if "job_tags" in value:
        import capo_panorama.types.job_tags_list

        out["JobTags"] = capo_panorama.types.job_tags_list._serialize_json(
            value["job_tags"]
        )
    return out
