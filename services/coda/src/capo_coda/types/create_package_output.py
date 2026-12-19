"""Generated from Smithy shape ``com.amazonaws.coda#CreatePackageOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.package_detail


class CreatePackageOutput(TypedDict, closed=True):
    package: "capo_coda.types.package_detail.PackageDetail"
    """<p>The created package.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreatePackageOutput) -> dict:
    out: dict = {}
    import capo_coda.types.package_detail

    out["Package"] = capo_coda.types.package_detail.serialize_aws_json_1_0(
        value["package"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreatePackageOutput:
    out: CreatePackageOutput = {}  # type: ignore[typeddict-item]
    if data.get("Package") is not None:
        import capo_coda.types.package_detail

        out["package"] = capo_coda.types.package_detail.deserialize_aws_json_1_0(
            data["Package"]
        )
    else:
        raise DeserializationError("CreatePackageOutput.package required")
    return out
