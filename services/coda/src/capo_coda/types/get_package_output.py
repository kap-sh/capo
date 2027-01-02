"""Generated from Smithy shape ``com.amazonaws.coda#GetPackageOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.package_detail


class GetPackageOutput(TypedDict, closed=True):
    package: "capo_coda.types.package_detail.PackageDetail"
    """<p>The package.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetPackageOutput:
    out: GetPackageOutput = {}  # type: ignore[typeddict-item]
    if data.get("Package") is not None:
        import capo_coda.types.package_detail

        out["package"] = capo_coda.types.package_detail._deserialize_aws_json_1_0(
            data["Package"]
        )
    else:
        raise DeserializationError("GetPackageOutput.package required")
    return out
